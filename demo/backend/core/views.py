from django.contrib.auth import authenticate
from rest_framework import generics, status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import BlogPost, Booking, Course, Review, ScheduleSlot, Teacher
from .serializers import (
    BlogPostDetailSerializer,
    BlogPostListSerializer,
    BookingReadSerializer,
    BookingSerializer,
    ContactRequestSerializer,
    CourseSerializer,
    LoginSerializer,
    RegisterSerializer,
    ReviewSerializer,
    RoomAvailabilityQuerySerializer,
    ScheduleSlotSerializer,
    TeacherSerializer,
    UserSerializer,
)
from .models_constants import KIND_ROOM, STATUS_CANCELLED


class TeacherListView(generics.ListAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class CourseListView(generics.ListAPIView):
    serializer_class = CourseSerializer

    def get_queryset(self):
        return Course.objects.select_related("teacher").filter(is_published=True)


class ScheduleListView(generics.ListAPIView):
    serializer_class = ScheduleSlotSerializer

    def get_queryset(self):
        return ScheduleSlot.objects.select_related("course__teacher").filter(course__is_published=True)


class ReviewListView(generics.ListAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(is_published=True)


class BlogListView(generics.ListAPIView):
    serializer_class = BlogPostListSerializer

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class BlogDetailView(generics.RetrieveAPIView):
    serializer_class = BlogPostDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class ContactView(generics.CreateAPIView):
    serializer_class = ContactRequestSerializer


class BookingCreateView(generics.CreateAPIView):
    serializer_class = BookingSerializer

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(user=user, status=Booking.STATUS_REQUESTED)


class MyBookingsView(generics.ListAPIView):
    serializer_class = BookingReadSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user).order_by("-date", "start_time")


class RoomAvailabilityView(APIView):
    """Fasce occupate delle sale prove per una data. Nessun dato personale."""

    def get(self, request):
        query = RoomAvailabilityQuerySerializer(data=request.query_params)
        if not query.is_valid():
            return Response({"detail": "Data non valida: usare il formato YYYY-MM-DD.", "errors": query.errors},
                            status=status.HTTP_400_BAD_REQUEST)
        date = query.validated_data["date"]
        busy = (
            Booking.objects.filter(kind=KIND_ROOM, date=date)
            .exclude(status=STATUS_CANCELLED)
            .order_by("start_time")
            .values("start_time", "end_time")
        )
        return Response({
            "date": date.isoformat(),
            "busy": [
                {"start_time": b["start_time"].strftime("%H:%M"), "end_time": b["end_time"].strftime("%H:%M")}
                for b in busy
            ],
        })


class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({"detail": "Dati di registrazione non validi.", "errors": serializer.errors},
                            status=status.HTTP_400_BAD_REQUEST)
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": UserSerializer(user).data}, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({"detail": "Inserire email e password."}, status=status.HTTP_400_BAD_REQUEST)
        email = serializer.validated_data["email"].strip().lower()
        user = authenticate(request, username=email, password=serializer.validated_data["password"])
        if user is None:
            return Response({"detail": "Email o password non corretti."}, status=status.HTTP_400_BAD_REQUEST)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": UserSerializer(user).data})


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)
