"""Django admin registration."""
from django.contrib import admin

from .models import (
    AdmissionInquiry,
    Certification,
    Course,
    GalleryImage,
    Instructor,
    NewsletterSubscriber,
    ScheduleItem,
    StudentApplication,
    Testimonial,
)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "level", "fee", "is_active")
    list_filter = ("category", "level", "is_active")
    search_fields = ("title", "instructor")
    prepopulated_fields = {"slug": ("title",)} if hasattr(Course, "slug") else {}


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "provider", "fee", "mode")
    list_filter = ("provider",)


@admin.register(ScheduleItem)
class ScheduleItemAdmin(admin.ModelAdmin):
    list_display = ("day", "time", "course", "instructor", "room", "batch", "program", "status")
    list_filter = ("day", "batch", "program", "status")


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ("name", "role")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("author", "course")


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("caption", "order")


@admin.register(AdmissionInquiry)
class AdmissionInquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "course", "program", "status", "created_at")
    list_filter = ("program", "status")
    search_fields = ("name", "phone", "email", "course")


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "created_at")

@admin.register(StudentApplication)
class StudentApplicationAdmin(admin.ModelAdmin):
    list_display = ("application_id", "name", "course", "program", "payment_method", "status", "created_at")
    list_filter = ("program", "status", "payment_method", "qualification")
    search_fields = ("application_id", "name", "phone", "email", "cnic", "course")
    readonly_fields = ("application_id", "created_at", "updated_at")
    ordering = ("-created_at",)