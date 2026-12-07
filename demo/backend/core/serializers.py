from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError as DjangoValidationError
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from rest_framework import serializers

from .booking import find_booking_conflict
from .models import BlogPost, Booking, ContactRequest, Course, Review, ScheduleSlot, Teacher

User = get_user_model()


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ["id", "name", "instrument", "bio"]


class CourseSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)

    class Meta:
        model = Course
        fields = ["id", "title", "instrument", "level", "description", "teacher", "price_note"]


class ScheduleSlotSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(source="course.title", read_only=True)
    teacher_name = serializers.SerializerMethodField()
    weekday_label = serializers.CharField(source="get_weekday_display", read_only=True)

    class Meta:
        model = ScheduleSlot
        fields = ["id", "course", "course_title", "teacher_name", "weekday", "weekday_label", "start_time", "end_time", "room"]

    def get_teacher_name(self, obj):
        return obj.course.teacher.name if obj.course.teacher_id else None


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["id", "author_name", "rating", "text", "source"]


class BlogPostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ["id", "title", "slug", "excerpt", "published_at"]


class BlogPostDetailSerializer(BlogPostListSerializer):
    class Meta(BlogPostListSerializer.Meta):
        fields = BlogPostListSerializer.Meta.fields + ["body"]


class ContactRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactRequest
        fields = ["id", "kind", "name", "email", "phone", "message", "privacy_accepted", "notified", "created_at"]
        read_only_fields = ["id", "notified", "created_at"]

    def validate_privacy_accepted(self, value):
        if value is not True:
            raise serializers.ValidationError("È necessario accettare l'informativa privacy.")
        return value

    def create(self, validated_data):
        contact = ContactRequest.objects.create(**validated_data)
        try:
            send_mail(
                subject=f"[CFM demo] Nuova richiesta: {contact.get_kind_display()}",
                message=(
                    f"Nome: {contact.name}\nEmail: {contact.email}\nTelefono: {contact.phone or '-'}\n\n"
                    f"{contact.message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_NOTIFY_EMAIL],
                fail_silently=False,
            )
            contact.notified = True
            contact.save(update_fields=["notified"])
        except Exception:
            # La richiesta resta salvata: notified rimane False.
            pass
        return contact


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            "id", "kind", "name", "email", "date", "start_time", "end_time",
            "teacher", "course", "status", "note",
        ]
        read_only_fields = ["id", "status"]

    def validate(self, attrs):
        kind = attrs.get("kind", getattr(self.instance, "kind", None))
        date = attrs.get("date", getattr(self.instance, "date", None))
        start = attrs.get("start_time", getattr(self.instance, "start_time", None))
        end = attrs.get("end_time", getattr(self.instance, "end_time", None))
        teacher = attrs.get("teacher", getattr(self.instance, "teacher", None))

        if kind == "lesson" and teacher is None:
            raise serializers.ValidationError({"teacher": "Per una lezione è necessario indicare il docente."})
        if date and date < timezone.localdate():
            raise serializers.ValidationError({"date": "La data non può essere nel passato."})
        if start and end and end <= start:
            raise serializers.ValidationError({"end_time": "L'orario di fine deve essere successivo all'inizio."})
        if date and start and end:
            conflict = find_booking_conflict(
                kind=kind,
                date=date,
                start_time=start,
                end_time=end,
                teacher_id=teacher.pk if teacher else None,
                exclude_pk=self.instance.pk if self.instance else None,
            )
            if conflict:
                raise serializers.ValidationError(conflict)
        try:
            # Riusa le regole del modello (incluso il controllo conflitti) come seconda linea di difesa.
            Booking(**{k: v for k, v in attrs.items()}, status=Booking.STATUS_REQUESTED).clean()
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.message_dict if hasattr(exc, "error_dict") else exc.messages)
        return attrs


class BookingReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "kind", "name", "email", "date", "start_time", "end_time", "teacher", "course", "status", "note"]


class RoomAvailabilityQuerySerializer(serializers.Serializer):
    date = serializers.DateField(
        error_messages={
            "invalid": "Data non valida: usare il formato YYYY-MM-DD.",
            "required": "Il parametro data è obbligatorio (YYYY-MM-DD).",
        }
    )


class RegisterSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8, error_messages={"min_length": "La password deve contenere almeno 8 caratteri."})

    def validate_email(self, value):
        value = value.strip().lower()
        if User.objects.filter(username=value).exists() or User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Esiste già un account con questa email.")
        return value

    def create(self, validated_data):
        email = validated_data["email"]
        user = User.objects.create_user(
            username=email,
            email=email,
            password=validated_data["password"],
            first_name=validated_data["name"],
        )
        return user


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


class UserSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="first_name", read_only=True)

    class Meta:
        model = User
        fields = ["id", "name", "email"]
