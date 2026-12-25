"""API views — read-only list views for content, create views for forms."""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .chat_models import ModelChain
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
from .serializers import (
    AdmissionInquirySerializer,
    ApplicationStatusSerializer,
    CertificationSerializer,
    CourseSerializer,
    GalleryImageSerializer,
    InstructorSerializer,
    NewsletterSubscriberSerializer,
    ScheduleItemSerializer,
    StudentApplicationSerializer,
    TestimonialSerializer,
)


class ActiveCourseListView(generics.ListAPIView):
    """Only is_active courses, for the public site."""
    serializer_class = CourseSerializer

    def get_queryset(self):
        return Course.objects.filter(is_active=True)


class CertificationListView(generics.ListAPIView):
    queryset = Certification.objects.all()
    serializer_class = CertificationSerializer


class ScheduleItemListView(generics.ListAPIView):
    queryset = ScheduleItem.objects.all()
    serializer_class = ScheduleItemSerializer


class InstructorListView(generics.ListAPIView):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer


class TestimonialListView(generics.ListAPIView):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer


class GalleryImageListView(generics.ListAPIView):
    queryset = GalleryImage.objects.all()
    serializer_class = GalleryImageSerializer


class AdmissionInquiryCreateView(generics.CreateAPIView):
    queryset = AdmissionInquiry.objects.all()
    serializer_class = AdmissionInquirySerializer


class NewsletterSubscribeView(APIView):
    """Idempotent subscribe — duplicate emails return 200 instead of 400."""

    def post(self, request):
        serializer = NewsletterSubscriberSerializer(data=request.data)
        email = (request.data.get("email") or "").strip().lower()
        if not email:
            return Response(
                {"error": "Email is required."}, status=status.HTTP_400_BAD_REQUEST
            )
        _, created = NewsletterSubscriber.objects.get_or_create(email=email)
        return Response(
            {"subscribed": True, "created": created},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


class HealthView(APIView):
    def get(self, request):
        return Response({"status": "ok"})

class ChatView(APIView):
    """Multi-model chatbot with automatic fallback.

    POST /api/chat/  { "message": "..." }
    → { "reply": "...", "suggestions": [...], "model": "...", "models_tried": [...] }

    Tries 11 models in order — if one fails, the next is tried instantly:
      1. Rule-based (keyword matching, always works)
      2. RAG (retrieval-augmented, always works)
      3. OpenAI GPT (if OPENAI_API_KEY set)
      4. Google Gemini (if GEMINI_API_KEY set)
      5. Anthropic Claude (if ANTHROPIC_API_KEY set)
      6. DeepSeek (if DEEPSEEK_API_KEY set)
      7. Groq Llama 3.3 (if GROQ_API_KEY set)
      8. Mistral (if MISTRAL_API_KEY set)
      9. Together AI (if TOGETHER_API_KEY set)
     10. Cohere (if COHERE_API_KEY set)
     11. Local template (smart DB-based fallback, always works)
    """

    _chain = None

    @classmethod
    def chain(cls):
        if cls._chain is None:
            cls._chain = ModelChain()
        return cls._chain

    def post(self, request):
        msg = (request.data.get("message") or "").strip()
        if not msg:
            return Response({
                "reply": "Please type a question.",
                "suggestions": ["List all courses", "What are the fees?", "Class schedule", "How to apply?"],
                "model": "none",
                "models_tried": [],
            }, status=status.HTTP_200_OK)

        context = (request.data.get("context") or "").strip() or None
        reply, model_name, suggestions, tried, sources, context_course = self.chain().respond(msg, context=context)
        return Response({
            "reply": reply,
            "suggestions": suggestions,
            "model": model_name,
            "models_tried": tried,
            "rag_sources": sources,
            "context_course": context_course,
        }, status=status.HTTP_200_OK)

class StudentApplicationCreateView(APIView):
    """POST /api/apply/ — submit a full student application.

    Returns the generated application_id for status tracking.
    """

    def post(self, request):
        serializer = StudentApplicationSerializer(data=request.data)
        if serializer.is_valid():
            app = serializer.save()
            return Response({
                "success": True,
                "application_id": app.application_id,
                "message": f"Application submitted! Your ID is {app.application_id}. Save it to track your status.",
                "status": app.status,
            }, status=status.HTTP_201_CREATED)
        return Response({
            "success": False,
            "errors": serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


class ApplicationStatusView(APIView):
    """GET /api/apply/<application_id>/ — track application status."""

    def get(self, request, application_id=None):
        try:
            app = StudentApplication.objects.get(application_id=application_id)
        except StudentApplication.DoesNotExist:
            return Response({
                "found": False,
                "message": "No application found with that ID. Please check and try again.",
            }, status=status.HTTP_404_NOT_FOUND)
        return Response({
            "found": True,
            "application_id": app.application_id,
            "name": app.name,
            "course": app.course,
            "program": app.program,
            "status": app.status,
            "created_at": app.created_at.isoformat(),
        }, status=status.HTTP_200_OK)