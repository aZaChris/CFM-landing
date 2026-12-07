"""Logica di conflitto delle prenotazioni, condivisa da modello e serializer."""

from django.utils import timezone

from .models_constants import KIND_LESSON, KIND_ROOM, STATUS_CANCELLED


def find_booking_conflict(*, kind, date, start_time, end_time, teacher_id=None, exclude_pk=None):
    """Ritorna un messaggio di errore in italiano se c'è un conflitto, altrimenti None.

    - Data nel passato: rifiutata.
    - Fine <= inizio: rifiutata.
    - Sala prove: nessuna sovrapposizione con altre prenotazioni room non annullate nella stessa data.
    - Lezione con docente: nessuna sovrapposizione con altre prenotazioni non annullate dello stesso docente.
    """
    from .models import Booking

    if date < timezone.localdate():
        return "La data non può essere nel passato."
    if end_time <= start_time:
        return "L'orario di fine deve essere successivo all'inizio."

    qs = Booking.objects.filter(date=date).exclude(status=STATUS_CANCELLED)
    if exclude_pk is not None:
        qs = qs.exclude(pk=exclude_pk)

    overlap = qs.filter(start_time__lt=end_time, end_time__gt=start_time)

    if kind == KIND_ROOM:
        if overlap.filter(kind=KIND_ROOM).exists():
            return "La sala prove è già occupata in questa fascia oraria."
    elif kind == KIND_LESSON and teacher_id is not None:
        if overlap.filter(teacher_id=teacher_id).exists():
            return "Il docente è già impegnato in questa fascia oraria."
    return None
