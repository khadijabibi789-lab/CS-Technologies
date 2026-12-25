"""API URL routes. Base: /api/"""
from django.urls import path

from . import views

urlpatterns = [
    path("health/", views.HealthView.as_view(), name="health"),
    path("courses/", views.ActiveCourseListView.as_view(), name="courses"),
    path("certifications/", views.CertificationListView.as_view(), name="certifications"),
    path("schedule/", views.ScheduleItemListView.as_view(), name="schedule"),
    path("instructors/", views.InstructorListView.as_view(), name="instructors"),
    path("testimonials/", views.TestimonialListView.as_view(), name="testimonials"),
    path("gallery/", views.GalleryImageListView.as_view(), name="gallery"),
    path("inquiry/", views.AdmissionInquiryCreateView.as_view(), name="inquiry"),
    path("newsletter/", views.NewsletterSubscribeView.as_view(), name="newsletter"),
    path("chat/", views.ChatView.as_view(), name="chat"),
    path("apply/", views.StudentApplicationCreateView.as_view(), name="apply"),
    path("apply/<str:application_id>/", views.ApplicationStatusView.as_view(), name="application-status"),
]