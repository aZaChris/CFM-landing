import os
from datetime import datetime, time, timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from core.models import BlogPost, Booking, Course, Review, ScheduleSlot, Teacher
from core.models_constants import KIND_LESSON, KIND_ROOM

DEMO_EMAIL = "allievo.demo@example.com"
DEFAULT_DEMO_PASSWORD = "demo-cfm-locale"  # solo sviluppo locale


class Command(BaseCommand):
    help = "Crea dati di esempio (demo) se non esistono ancora corsi."

    def handle(self, *args, **options):
        if Course.objects.exists():
            self.stdout.write("Dati demo già presenti: nessuna modifica.")
            return

        teachers = {
            "chitarra": Teacher.objects.create(
                name="Docente esempio A", instrument="Chitarra",
                bio="Esempio/demo: biografia placeholder.",
            ),
            "pianoforte": Teacher.objects.create(
                name="Docente esempio B", instrument="Pianoforte",
                bio="Esempio/demo: biografia placeholder.",
            ),
            "canto": Teacher.objects.create(
                name="Docente esempio C", instrument="Canto",
                bio="Esempio/demo: biografia placeholder.",
            ),
            "batteria": Teacher.objects.create(
                name="Docente esempio D", instrument="Batteria",
                bio="Esempio/demo: biografia placeholder.",
            ),
        }

        courses_spec = [
            ("Corso di chitarra (esempio)", "Chitarra", Course.LEVEL_BASE, "chitarra",
             [(1, time(17, 0), time(18, 0), "Aula 1"), (3, time(17, 0), time(18, 0), "Aula 1")]),
            ("Corso di pianoforte (esempio)", "Pianoforte", Course.LEVEL_INTERMEDIO, "pianoforte",
             [(2, time(16, 0), time(17, 0), "Aula 2")]),
            ("Corso di canto (esempio)", "Canto", Course.LEVEL_BASE, "canto",
             [(4, time(18, 0), time(19, 0), "Aula 3")]),
            ("Corso di batteria (esempio)", "Batteria", Course.LEVEL_AVANZATO, "batteria",
             [(5, time(10, 0), time(11, 30), "Sala prove")]),
        ]
        for title, instrument, level, teacher_key, slots in courses_spec:
            course = Course.objects.create(
                title=title,
                instrument=instrument,
                level=level,
                description="Esempio/demo: descrizione placeholder, da sostituire con i contenuti reali.",
                teacher=teachers[teacher_key],
                price_note="Prezzo da confermare",
                is_published=True,
            )
            for weekday, start, end, room in slots:
                ScheduleSlot.objects.create(course=course, weekday=weekday, start_time=start, end_time=end, room=room)

        Review.objects.create(
            author_name="Daniele Ferlazzo",
            rating=5,
            text=(
                "Scuola di Musica eccezionale, ambiente caloroso e professionale, mi sono divertito e ho imparato "
                "tanto con i maestri che non si limitano a lezioni private ma coinvolgono gli allievi in esibizioni "
                "dal vivo."
            ),
            source="Google",
            is_published=True,
        )
        Review.objects.create(
            author_name="Giuseppe Madonia",
            rating=5,
            text=(
                "Scuola di Musica professionale e seria, personale sempre disponibile e gentile. Attrezzatura nelle "
                "varie aule sofisticata e di qualità. Ottima sala prove con ambiente climatizzato e strumentazione "
                "veramente super!"
            ),
            source="Google",
            is_published=True,
        )

        now = timezone.now()
        for i in range(1, 4):
            BlogPost.objects.create(
                title=f"Articolo di esempio {i}",
                slug=f"articolo-esempio-{i}",
                excerpt="Esempio/demo: estratto placeholder.",
                body="Esempio/demo: contenuto generico di prova, non contiene informazioni su prezzi o orari.",
                published_at=now,
                is_published=True,
            )

        User = get_user_model()
        demo_password = os.environ.get("DEMO_PASSWORD", DEFAULT_DEMO_PASSWORD)
        user, created = User.objects.get_or_create(
            username=DEMO_EMAIL,
            defaults={"email": DEMO_EMAIL, "first_name": "Allievo demo"},
        )
        user.set_password(demo_password)
        user.save()

        tomorrow = timezone.localdate() + timedelta(days=1)
        Booking.objects.create(
            kind=KIND_ROOM, user=user, name="Allievo demo", email=DEMO_EMAIL,
            date=tomorrow, start_time=time(10, 0), end_time=time(12, 0),
            status=Booking.STATUS_CONFIRMED, note="Esempio/demo: sala prove.",
        )
        Booking.objects.create(
            kind=KIND_LESSON, user=user, name="Allievo demo", email=DEMO_EMAIL,
            date=tomorrow + timedelta(days=1), start_time=time(17, 0), end_time=time(18, 0),
            teacher=teachers["chitarra"], course=Course.objects.get(title="Corso di chitarra (esempio)"),
            status=Booking.STATUS_CONFIRMED, note="Esempio/demo: lezione.",
        )

        self.stdout.write(self.style.SUCCESS("Dati demo creati (esempio/demo)."))
