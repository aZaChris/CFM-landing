from datetime import time, timedelta

from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from .models import Booking, ContactRequest, Teacher
from .models_constants import KIND_LESSON, KIND_ROOM


def future_date(days=3):
    return timezone.localdate() + timedelta(days=days)


class RoomConflictTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.date = future_date()
        Booking.objects.create(
            kind=KIND_ROOM, name="Primo", email="primo@example.com", date=self.date,
            start_time=time(10, 0), end_time=time(12, 0), status=Booking.STATUS_CONFIRMED,
        )

    def test_sala_sovrapposta_rifiutata(self):
        response = self.client.post(reverse("bookings"), {
            "kind": KIND_ROOM, "name": "Secondo", "email": "s@example.com", "date": self.date.isoformat(),
            "start_time": "11:00", "end_time": "13:00",
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("sala prove è già occupata", str(response.data))

    def test_sala_non_sovrapposta_accettata(self):
        response = self.client.post(reverse("bookings"), {
            "kind": KIND_ROOM, "name": "Secondo", "email": "s@example.com", "date": self.date.isoformat(),
            "start_time": "12:00", "end_time": "13:00",
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["status"], Booking.STATUS_REQUESTED)

    def test_prenotazione_annullata_non_blocca(self):
        Booking.objects.filter(name="Primo").update(status=Booking.STATUS_CANCELLED)
        response = self.client.post(reverse("bookings"), {
            "kind": KIND_ROOM, "name": "Secondo", "email": "s@example.com", "date": self.date.isoformat(),
            "start_time": "10:00", "end_time": "11:00",
        }, format="json")
        self.assertEqual(response.status_code, 201)


class TeacherConflictTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.date = future_date()
        self.teacher = Teacher.objects.create(name="Docente test", instrument="Chitarra")
        Booking.objects.create(
            kind=KIND_LESSON, name="Allievo A", email="a@example.com", date=self.date,
            start_time=time(17, 0), end_time=time(18, 0), teacher=self.teacher,
            status=Booking.STATUS_CONFIRMED,
        )

    def test_docente_gia_impegnato_rifiutato(self):
        response = self.client.post(reverse("bookings"), {
            "kind": KIND_LESSON, "name": "Allievo B", "email": "b@example.com", "date": self.date.isoformat(),
            "start_time": "17:30", "end_time": "18:30", "teacher": self.teacher.pk,
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("docente è già impegnato", str(response.data))


class BookingValidationTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_data_passata_rifiutata(self):
        past = timezone.localdate() - timedelta(days=1)
        response = self.client.post(reverse("bookings"), {
            "kind": KIND_ROOM, "name": "Passato", "email": "p@example.com", "date": past.isoformat(),
            "start_time": "10:00", "end_time": "11:00",
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("passato", str(response.data))

    def test_fine_prima_dell_inizio_rifiutata(self):
        response = self.client.post(reverse("bookings"), {
            "kind": KIND_ROOM, "name": "Orario", "email": "o@example.com", "date": future_date().isoformat(),
            "start_time": "12:00", "end_time": "11:00",
        }, format="json")
        self.assertEqual(response.status_code, 400)


class ContactTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        CONTACT_NOTIFY_EMAIL="segreteria@example.com",
    )
    def test_consenso_privacy_obbligatorio(self):
        response = self.client.post(reverse("contact"), {
            "kind": "info", "name": "Mario", "email": "mario@example.com",
            "message": "Vorrei informazioni.", "privacy_accepted": False,
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(ContactRequest.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        CONTACT_NOTIFY_EMAIL="segreteria@example.com",
    )
    def test_contatto_invia_una_email(self):
        response = self.client.post(reverse("contact"), {
            "kind": "trial", "name": "Mario", "email": "mario@example.com",
            "message": "Vorrei una lezione di prova.", "privacy_accepted": True,
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["segreteria@example.com"])
        contact = ContactRequest.objects.get()
        self.assertTrue(contact.notified)


class AuthTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_login_errato_400(self):
        response = self.client.post(reverse("login"), {
            "email": "nessuno@example.com", "password": "sbagliata123",
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertNotIn("token", response.data)

    def test_register_poi_me_con_token(self):
        response = self.client.post(reverse("register"), {
            "name": "Anna", "email": "anna@example.com", "password": "password-lunga",
        }, format="json")
        self.assertEqual(response.status_code, 201)
        token = response.data["token"]
        me = APIClient()
        me.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        self.assertEqual(me.get(reverse("me")).data["email"], "anna@example.com")

    def test_password_troppo_corta_rifiutata(self):
        response = self.client.post(reverse("register"), {
            "name": "Anna", "email": "anna2@example.com", "password": "corta",
        }, format="json")
        self.assertEqual(response.status_code, 400)


class RoomAvailabilityTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_data_non_valida_400(self):
        response = self.client.get(reverse("room-availability"), {"date": "31-02-2030"})
        self.assertEqual(response.status_code, 400)

    def test_data_mancante_400(self):
        response = self.client.get(reverse("room-availability"))
        self.assertEqual(response.status_code, 400)
