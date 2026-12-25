"""Database models for CS Technologies Rawalpindi.

All content models (Course, Certification, etc.) are editable via Django admin.
Inquiry + Newsletter models capture form submissions from the website.
"""
from django.db import models


class TimeStamped(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Course(TimeStamped):
    CATEGORY_CHOICES = [
        ("programming", "Programming"),
        ("web", "Web Development"),
        ("networking", "Networking"),
        ("security", "Cybersecurity"),
        ("design", "Graphics/Design"),
        ("office", "Office/Freelancing"),
    ]
    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
        ("mixed", "Beginner→Advanced"),
    ]
    MODE_CHOICES = [
        ("onsite", "Onsite"),
        ("online", "Online"),
        ("both", "Onsite/Online"),
    ]

    title = models.CharField(max_length=200, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    icon = models.CharField(max_length=100, default="fa-solid fa-book")
    duration = models.CharField(max_length=50)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    fee = models.CharField(max_length=50)
    mode = models.CharField(max_length=20, choices=MODE_CHOICES, default="both")
    instructor = models.CharField(max_length=100)
    syllabus = models.JSONField(default=list, blank=True)
    requirements = models.JSONField(default=list, blank=True)
    certification = models.CharField(max_length=300, blank=True, default="")
    projects = models.JSONField(default=list, blank=True)
    content = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class Certification(TimeStamped):
    name = models.CharField(max_length=200)
    provider = models.CharField(max_length=100)
    fee = models.CharField(max_length=50)
    mode = models.CharField(max_length=50, default="Online")

    class Meta:
        ordering = ["provider", "name"]

    def __str__(self):
        return f"{self.name} ({self.provider})"


class ScheduleItem(TimeStamped):
    DAY_CHOICES = [(d, d) for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]]
    BATCH_CHOICES = [("morning", "Morning"), ("evening", "Evening")]
    PROGRAM_CHOICES = [("regular", "Regular"), ("government", "Government")]
    STATUS_CHOICES = [
        ("running", "Running"),
        ("upcoming", "Upcoming"),
        ("open", "Admissions Open"),
    ]

    day = models.CharField(max_length=3, choices=DAY_CHOICES)
    time = models.CharField(max_length=50)
    course = models.CharField(max_length=200)
    instructor = models.CharField(max_length=100)
    room = models.CharField(max_length=50)
    batch = models.CharField(max_length=10, choices=BATCH_CHOICES)
    program = models.CharField(max_length=10, choices=PROGRAM_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="open")
    start_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["day", "time"]

    def __str__(self):
        return f"{self.day} {self.time} — {self.course}"


class Instructor(TimeStamped):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    certs = models.JSONField(default=list, blank=True)
    img = models.URLField()
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    email = models.EmailField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Testimonial(TimeStamped):
    quote = models.TextField()
    author = models.CharField(max_length=100)
    course = models.CharField(max_length=100)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.author} — {self.course}"


class GalleryImage(TimeStamped):
    src = models.URLField()
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.caption or self.src


class AdmissionInquiry(TimeStamped):
    PROGRAM_CHOICES = [
        ("regular", "Regular"),
        ("navttc", "NAVTTC (Government)"),
        ("huawei", "Huawei ICT Academy"),
    ]
    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("enrolled", "Enrolled"),
        ("rejected", "Rejected"),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    email = models.EmailField()
    course = models.CharField(max_length=200)
    program = models.CharField(max_length=10, choices=PROGRAM_CHOICES)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="new")

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.course}"


class NewsletterSubscriber(TimeStamped):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email

class StudentApplication(TimeStamped):
    """Full student application for course enrollment."""
    PROGRAM_CHOICES = [
        ("regular", "Regular"),
        ("navttc", "NAVTTC (Government)"),
        ("huawei", "Huawei ICT Academy"),
    ]
    GENDER_CHOICES = [
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other"),
    ]
    BATCH_CHOICES = [
        ("morning", "Morning"),
        ("evening", "Evening"),
        ("weekend", "Weekend"),
    ]
    PAYMENT_CHOICES = [
        ("full", "Full Payment"),
        ("installment_2", "2 Installments"),
        ("installment_3", "3 Installments"),
        ("navttc_free", "NAVTTC (Free)"),
    ]
    STATUS_CHOICES = [
        ("pending", "Pending Review"),
        ("under_review", "Under Review"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("enrolled", "Enrolled"),
    ]
    QUALIFICATION_CHOICES = [
        ("matric", "Matric / O-Level"),
        ("intermediate", "Intermediate / A-Level"),
        ("bachelor", "Bachelor's Degree"),
        ("master", "Master's Degree"),
        ("other", "Other"),
    ]

    application_id = models.CharField(max_length=20, unique=True, editable=False)
    # Personal
    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100, blank=True)
    cnic = models.CharField(max_length=20, blank=True)
    dob = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    phone = models.CharField(max_length=30)
    email = models.EmailField()
    address = models.TextField(blank=True)
    city = models.CharField(max_length=50, blank=True)
    # Education
    qualification = models.CharField(max_length=20, choices=QUALIFICATION_CHOICES, blank=True)
    education_institute = models.CharField(max_length=200, blank=True)
    graduation_year = models.CharField(max_length=4, blank=True)
    percentage = models.CharField(max_length=10, blank=True)
    # Course
    course = models.CharField(max_length=200)
    program = models.CharField(max_length=10, choices=PROGRAM_CHOICES, default="regular")
    preferred_batch = models.CharField(max_length=10, choices=BATCH_CHOICES, blank=True)
    preferred_mode = models.CharField(max_length=10, blank=True)
    # Payment
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default="full")
    # Extra
    message = models.TextField(blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default="pending")

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.application_id} — {self.name} — {self.course}"

    def save(self, *args, **kwargs):
        if not self.application_id:
            import random, string
            prefix = "CSA"
            code = "".join(random.choices(string.digits, k=6))
            self.application_id = f"{prefix}{code}"
            while StudentApplication.objects.filter(application_id=self.application_id).exists():
                code = "".join(random.choices(string.digits, k=6))
                self.application_id = f"{prefix}{code}"
        super().save(*args, **kwargs)