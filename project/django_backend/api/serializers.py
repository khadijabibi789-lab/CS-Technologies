"""DRF serializers."""
from rest_framework import serializers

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


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            "id", "title", "category", "icon", "duration", "level",
            "fee", "mode", "instructor", "syllabus", "requirements",
            "certification", "projects", "content", "is_active",
        ]


class CertificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certification
        fields = ["id", "name", "provider", "fee", "mode"]


class ScheduleItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScheduleItem
        fields = [
            "id", "day", "time", "course", "instructor", "room",
            "batch", "program", "status", "start_date",
        ]


class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = ["id", "name", "role", "certs", "img", "linkedin", "twitter", "email"]


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = ["id", "quote", "author", "course"]


class GalleryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryImage
        fields = ["id", "src", "caption", "order"]


class AdmissionInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionInquiry
        fields = [
            "id", "name", "phone", "email", "course", "program",
            "message", "status", "created_at",
        ]
        read_only_fields = ["id", "status", "created_at"]


class NewsletterSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscriber
        fields = ["id", "email", "created_at"]
        read_only_fields = ["id", "created_at"]

class StudentApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentApplication
        fields = [
            "application_id", "name", "father_name", "cnic", "dob", "gender",
            "phone", "email", "address", "city",
            "qualification", "education_institute", "graduation_year", "percentage",
            "course", "program", "preferred_batch", "preferred_mode",
            "payment_method", "message", "status", "created_at",
        ]
        read_only_fields = ["application_id", "status", "created_at"]


class ApplicationStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentApplication
        fields = ["application_id", "name", "course", "program", "status", "created_at"]