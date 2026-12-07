from django.contrib import admin

from .models import BlogPost, Booking, ContactRequest, Course, Review, ScheduleSlot, Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ["name", "instrument"]
    search_fields = ["name", "instrument"]


class ScheduleSlotInline(admin.TabularInline):
    model = ScheduleSlot
    extra = 0


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["title", "instrument", "level", "teacher", "is_published"]
    list_editable = ["is_published"]
    list_filter = ["is_published", "level", "instrument"]
    search_fields = ["title", "instrument"]
    inlines = [ScheduleSlotInline]


@admin.register(ScheduleSlot)
class ScheduleSlotAdmin(admin.ModelAdmin):
    list_display = ["course", "weekday", "start_time", "end_time", "room"]
    list_filter = ["weekday"]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["author_name", "rating", "source", "is_published"]
    list_editable = ["is_published"]
    list_filter = ["is_published", "rating", "source"]
    search_fields = ["author_name", "text"]


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ["title", "published_at", "is_published"]
    list_editable = ["is_published"]
    list_filter = ["is_published"]
    search_fields = ["title", "body"]
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["kind", "name", "email", "date", "start_time", "end_time", "teacher", "status"]
    list_editable = ["status"]
    list_filter = ["status", "kind", "date"]
    search_fields = ["name", "email"]


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "kind", "notified", "created_at"]
    list_filter = ["kind", "notified"]
    search_fields = ["name", "email"]
