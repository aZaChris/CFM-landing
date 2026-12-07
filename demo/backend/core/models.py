from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from .booking import find_booking_conflict

WEEKDAY_CHOICES = [
    (0, "Lunedì"),
    (1, "Martedì"),
    (2, "Mercoledì"),
    (3, "Giovedì"),
    (4, "Venerdì"),
    (5, "Sabato"),
    (6, "Domenica"),
]


class Teacher(models.Model):
    name = models.CharField("nome", max_length=120)
    instrument = models.CharField("strumento", max_length=120)
    bio = models.TextField("biografia", blank=True, help_text="Esempio/demo: testo placeholder.")

    class Meta:
        ordering = ["name"]
        verbose_name = "docente"
        verbose_name_plural = "docenti"

    def __str__(self):
        return f"{self.name} ({self.instrument})"


class Course(models.Model):
    LEVEL_BASE = "base"
    LEVEL_INTERMEDIO = "intermedio"
    LEVEL_AVANZATO = "avanzato"
    LEVEL_CHOICES = [
        (LEVEL_BASE, "Base"),
        (LEVEL_INTERMEDIO, "Intermedio"),
        (LEVEL_AVANZATO, "Avanzato"),
    ]

    title = models.CharField("titolo", max_length=160)
    instrument = models.CharField("strumento", max_length=120)
    level = models.CharField("livello", max_length=20, choices=LEVEL_CHOICES, default=LEVEL_BASE)
    description = models.TextField("descrizione", blank=True, help_text="Esempio/demo: testo placeholder.")
    teacher = models.ForeignKey(
        Teacher,
        verbose_name="docente",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="courses",
    )
    price_note = models.CharField("nota prezzo", max_length=200, default="Prezzo da confermare")
    is_published = models.BooleanField("pubblicato", default=False)

    class Meta:
        ordering = ["title"]
        verbose_name = "corso"
        verbose_name_plural = "corsi"

    def __str__(self):
        return self.title


class ScheduleSlot(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="slots", verbose_name="corso")
    weekday = models.PositiveSmallIntegerField("giorno", choices=WEEKDAY_CHOICES)
    start_time = models.TimeField("inizio")
    end_time = models.TimeField("fine")
    room = models.CharField("sala", max_length=80, blank=True)

    class Meta:
        ordering = ["weekday", "start_time"]
        verbose_name = "fascia oraria"
        verbose_name_plural = "fasce orarie"

    def clean(self):
        if self.weekday is not None and not 0 <= self.weekday <= 6:
            raise ValidationError({"weekday": "Il giorno deve essere compreso tra 0 (lunedì) e 6 (domenica)."})
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValidationError({"end_time": "L'orario di fine deve essere successivo all'inizio."})

    def __str__(self):
        return f"{self.course} - {self.get_weekday_display()} {self.start_time:%H:%M}-{self.end_time:%H:%M}"


class Review(models.Model):
    author_name = models.CharField("autore", max_length=120)
    rating = models.PositiveSmallIntegerField("voto")
    text = models.TextField("testo")
    source = models.CharField("fonte", max_length=60, default="Google")
    is_published = models.BooleanField("pubblicata", default=False)

    class Meta:
        ordering = ["-id"]
        verbose_name = "recensione"
        verbose_name_plural = "recensioni"

    def clean(self):
        if not 1 <= (self.rating or 0) <= 5:
            raise ValidationError({"rating": "Il voto deve essere tra 1 e 5."})

    def __str__(self):
        return f"{self.author_name} ({self.rating}/5)"


class ContactRequest(models.Model):
    KIND_INFO = "info"
    KIND_TRIAL = "trial"
    KIND_CHOICES = [(KIND_INFO, "Informazioni"), (KIND_TRIAL, "Richiesta lezione di prova")]

    kind = models.CharField("tipo", max_length=10, choices=KIND_CHOICES, default=KIND_INFO)
    name = models.CharField("nome", max_length=120)
    email = models.EmailField("email")
    phone = models.CharField("telefono", max_length=40, blank=True)
    message = models.TextField("messaggio")
    privacy_accepted = models.BooleanField("privacy accettata", default=False)
    notified = models.BooleanField("notifica inviata", default=False)
    created_at = models.DateTimeField("creata il", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "richiesta di contatto"
        verbose_name_plural = "richieste di contatto"

    def __str__(self):
        return f"{self.name} - {self.get_kind_display()}"


class Booking(models.Model):
    KIND_LESSON = "lesson"
    KIND_ROOM = "room"
    KIND_CHOICES = [(KIND_LESSON, "Lezione"), (KIND_ROOM, "Sala prove")]

    STATUS_REQUESTED = "requested"
    STATUS_CONFIRMED = "confirmed"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_REQUESTED, "Richiesta"),
        (STATUS_CONFIRMED, "Confermata"),
        (STATUS_CANCELLED, "Annullata"),
    ]

    kind = models.CharField("tipo", max_length=10, choices=KIND_CHOICES)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="allievo",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="bookings",
    )
    name = models.CharField("nome", max_length=120)
    email = models.EmailField("email")
    date = models.DateField("data")
    start_time = models.TimeField("inizio")
    end_time = models.TimeField("fine")
    teacher = models.ForeignKey(
        Teacher,
        verbose_name="docente",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="bookings",
    )
    course = models.ForeignKey(
        Course,
        verbose_name="corso",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="bookings",
    )
    status = models.CharField("stato", max_length=12, choices=STATUS_CHOICES, default=STATUS_REQUESTED)
    note = models.TextField("note", blank=True)

    class Meta:
        ordering = ["-date", "start_time"]
        verbose_name = "prenotazione"
        verbose_name_plural = "prenotazioni"

    def clean(self):
        errors = {}
        if self.date and self.date < timezone.localdate():
            errors["date"] = "La data non può essere nel passato."
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            errors["end_time"] = "L'orario di fine deve essere successivo all'inizio."
        if self.kind == self.KIND_LESSON and self.teacher_id is None:
            errors["teacher"] = "Per una lezione è necessario indicare il docente."
        if errors:
            raise ValidationError(errors)
        if self.date and self.start_time and self.end_time and self.status != self.STATUS_CANCELLED:
            conflict = find_booking_conflict(
                kind=self.kind,
                date=self.date,
                start_time=self.start_time,
                end_time=self.end_time,
                teacher_id=self.teacher_id,
                exclude_pk=self.pk,
            )
            if conflict:
                raise ValidationError(conflict)

    def __str__(self):
        return f"{self.get_kind_display()} {self.date} {self.start_time:%H:%M}-{self.end_time:%H:%M} ({self.name})"


class BlogPost(models.Model):
    title = models.CharField("titolo", max_length=180)
    slug = models.SlugField("slug", max_length=200, unique=True)
    excerpt = models.CharField("estratto", max_length=300, blank=True)
    body = models.TextField("testo", help_text="Esempio/demo: contenuto generico.")
    published_at = models.DateTimeField("pubblicato il", null=True, blank=True)
    is_published = models.BooleanField("pubblicato", default=False)

    class Meta:
        ordering = ["-published_at", "-id"]
        verbose_name = "articolo"
        verbose_name_plural = "articoli"

    def __str__(self):
        return self.title
