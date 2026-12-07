from django.urls import path

from . import views

urlpatterns = [
    path("teachers/", views.TeacherListView.as_view(), name="teachers"),
    path("courses/", views.CourseListView.as_view(), name="courses"),
    path("schedule/", views.ScheduleListView.as_view(), name="schedule"),
    path("reviews/", views.ReviewListView.as_view(), name="reviews"),
    path("blog/", views.BlogListView.as_view(), name="blog"),
    path("blog/<slug:slug>/", views.BlogDetailView.as_view(), name="blog-detail"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("bookings/", views.BookingCreateView.as_view(), name="bookings"),
    path("bookings/mine/", views.MyBookingsView.as_view(), name="bookings-mine"),
    path("room-availability/", views.RoomAvailabilityView.as_view(), name="room-availability"),
    path("auth/register/", views.RegisterView.as_view(), name="register"),
    path("auth/login/", views.LoginView.as_view(), name="login"),
    path("auth/me/", views.MeView.as_view(), name="me"),
]
