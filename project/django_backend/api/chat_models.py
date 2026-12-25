"""Multi-model chatbot with automatic fallback.

If one model fails (no API key, network error, timeout, rate limit),
the next model in the chain is tried instantly — the user always gets
an answer.

Model priority (first match wins):
  1. RuleBasedModel    — keyword matching against DB (always works)
  2. RAGModel           — retrieval-augmented from DB (always works)
  3. OpenAIModel        — GPT-4o-mini via OpenAI API (needs OPENAI_API_KEY)
  4. GeminiModel        — Gemini 1.5 Flash via Google API (needs GEMINI_API_KEY)
  5. ClaudeModel        — Claude 3.5 Sonnet via Anthropic API (needs ANTHROPIC_API_KEY)
  6. DeepSeekModel      — DeepSeek Chat via DeepSeek API (needs DEEPSEEK_API_KEY)
  7. GroqModel          — Llama 3.3 via Groq API (needs GROQ_API_KEY)
  8. MistralModel       — Mistral via Mistral API (needs MISTRAL_API_KEY)
  9. TogetherModel      — Llama via Together AI API (needs TOGETHER_API_KEY)
  10. CohereModel       — Command R via Cohere API (needs COHERE_API_KEY)
  11. LocalTemplateModel — smart template responses from DB (always works)

The rule-based model handles known intents (courses, fees, schedule, etc.).
If it returns a low-confidence "fallback" response, the chain tries the
AI models to generate a richer answer. If all AI models are unavailable,
the local template model provides a guaranteed intelligent fallback.
"""
import os
import logging

logger = logging.getLogger(__name__)

# ── Sentinels ──────────────────────────────────────────────
FALLBACK_REPLY = "I'm not sure I understood that."
CONFIDENT = "confident"
FALLBACK = "fallback"


class ModelResult:
    """Wrapper for a model response."""

    def __init__(self, reply, confidence=CONFIDENT, model="", suggestions=None, context_course=None):
        self.reply = reply
        self.confidence = confidence
        self.model = model
        self.suggestions = suggestions or []
        self.context_course = context_course


class BaseChatModel:
    """Base class — subclasses implement .respond(message)."""

    name = "base"

    def respond(self, message, rag_context=None, context=None):
        """Return a ModelResult or raise Exception."""
        raise NotImplementedError

    def is_available(self):
        """Return True if this model can be used (key configured, etc.)."""
        return True


# ── 1. Rule-Based Model (always works) ─────────────────────
class RuleBasedModel(BaseChatModel):
    name = "rule-based"

    def __init__(self):
        from .models import Certification, Course, Instructor, ScheduleItem

        self.Course = Course
        self.Certification = Certification
        self.Instructor = Instructor
        self.ScheduleItem = ScheduleItem

    def respond(self, message, rag_context=None, context=None):
        m = message.strip().lower()
        has = lambda *kw: any(k in m for k in kw)
        S = self._suggestions()

        # Resolve context course (if any)
        ctx_course = None
        if context:
            try:
                ctx_course = self.Course.objects.filter(is_active=True, title__iexact=context).first()
            except Exception:
                pass

        if has("hi", "hello", "salam", "assalam", "hey", "start"):
            return ModelResult(
                "Hello! 👋 Welcome to CS Technologies Rawalpindi. I can help you with courses, fees, schedule, admissions, NAVTTC/Huawei programs, and contact info. What would you like to know?",
                CONFIDENT, self.name, S,
            )
        if has("thank", "thanks", "shukria", "great", "awesome"):
            return ModelResult("You're welcome! 😊 Is there anything else I can help you with?", CONFIDENT, self.name, S)
        if has("navttc", "youth", "stipend", "free training", "government"):
            return ModelResult(
                "🏛️ NAVTTC Programs (Prime Minister's Youth Skills Programme):\n• Free 3–6 month digital skills courses\n• Eligibility: Age 18–40, Matric pass\n• Monthly stipend provided\n• Apply via our admission form (select 'NAVTTC' as program type) or visit the campus.\nWould you like me to share available NAVTTC courses?",
                CONFIDENT, self.name, ["How to apply?", "Class schedule", "Contact & location", "List all courses"],
            )
        if has("huawei", "hcia", "hcip", "ict academy"):
            certs = self.Certification.objects.filter(provider__icontains="huawei")
            names = ", ".join(c.name for c in certs) or "HCIA-Datacom, HCIA-Cloud, HCIA-AI"
            return ModelResult(
                f"🔌 Huawei ICT Academy at CS Technologies:\n• Tracks: {names}\n• HCIA (associate) → HCIP (professional) path\n• Discounted exam vouchers for enrolled students\n• Instructor-led classes + Huawei iLearning portal\nSelect 'Huawei ICT Academy' in the admission form to enroll.",
                CONFIDENT, self.name, ["Certifications", "What are the fees?", "How to apply?", "Class schedule"],
            )
        if has("certif", "certificate", "exam", "voucher", "cisco", "comptia", "ceh", "ccna"):
            rows = self.Certification.objects.all()
            lines = [f"• {c.name} ({c.provider}) — {c.fee}" for c in rows]
            return ModelResult(
                "📜 Certifications available:\n" + "\n".join(lines) + "\nIn-house certificates are included free with each course. International exam vouchers can be purchased at the listed fees.",
                CONFIDENT, self.name, ["How to apply?", "Huawei certifications", "List all courses", "Contact & location"],
            )

        # Context-aware fee query — return only the context course's fee
        if has("fee", "fees", "cost", "price", "charges", "how much"):
            if ctx_course:
                return ModelResult(
                    f"💰 {ctx_course.title} — Fee: {ctx_course.fee}\n• Duration: {ctx_course.duration}\n• Mode: {ctx_course.mode}\nInstallments & government subsidies available. NAVTTC programs are free with a stipend.",
                    CONFIDENT, self.name, ["How to apply?", "Class schedule", "Syllabus", "List all courses"],
                    context_course=ctx_course.title,
                )
            courses = self.Course.objects.filter(is_active=True).order_by("fee")
            lines = [f"• {c.title}: {c.fee}" for c in courses[:8]]
            more = f"\n...and {courses.count() - 8} more courses." if courses.count() > 8 else ""
            return ModelResult(
                "💰 Course fees (top 8 by price):\n" + "\n".join(lines) + more + "\nInstallments & government subsidies available. NAVTTC programs are free with a stipend.",
                CONFIDENT, self.name, ["List all courses", "NAVTTC programs", "How to apply?", "Contact & location"],
            )

        # Context-aware schedule query — return only the context course's schedule
        if has("schedule", "timing", "timetable", "batch", "class time", "when"):
            if ctx_course:
                rows = self.ScheduleItem.objects.filter(course__icontains=ctx_course.title)
                if rows.exists():
                    lines = [f"• {r.day} {r.time}: {r.course} ({r.batch}, {r.room})" for r in rows]
                    return ModelResult(
                        f"🗓️ {ctx_course.title} schedule:\n" + "\n".join(lines),
                        CONFIDENT, self.name, ["How to apply?", "What are the fees?", "Syllabus", "List all courses"],
                        context_course=ctx_course.title,
                    )
                return ModelResult(
                    f"🗓️ No specific schedule found for {ctx_course.title}. Morning & evening batches are available. Check the Schedule page for the full timetable.",
                    CONFIDENT, self.name, ["How to apply?", "What are the fees?", "List all courses"],
                    context_course=ctx_course.title,
                )
            rows = self.ScheduleItem.objects.all()[:6]
            lines = [f"• {r.day} {r.time}: {r.course} ({r.batch}, {r.room})" for r in rows]
            return ModelResult(
                "🗓️ Upcoming classes (first 6):\n" + "\n".join(lines) + "\nView the full weekly timetable on the Schedule section of the website. Morning & evening batches available.",
                CONFIDENT, self.name, ["How to apply?", "List all courses", "Contact & location", "NAVTTC programs"],
            )

        # Context-aware syllabus query — return only the context course's syllabus
        if has("syllabus", "topics", "curriculum", "what will i learn", "content"):
            if ctx_course:
                topics = "\n".join(f"  {i+1}. {t}" for i, t in enumerate(ctx_course.syllabus))
                return ModelResult(
                    f"📚 {ctx_course.title} — Syllabus:\n{topics}\nDuration: {ctx_course.duration} • Level: {ctx_course.level.title()}",
                    CONFIDENT, self.name, ["What are the fees?", "How to apply?", "Class schedule", "List all courses"],
                    context_course=ctx_course.title,
                )

        # Context-aware duration/instructor query
        if has("duration", "how long", "instructor", "who teaches", "teacher"):
            if ctx_course:
                info = f"📚 {ctx_course.title}\n• Duration: {ctx_course.duration}\n• Instructor: {ctx_course.instructor}\n• Mode: {ctx_course.mode}"
                return ModelResult(
                    info,
                    CONFIDENT, self.name, ["What are the fees?", "Syllabus", "How to apply?", "List all courses"],
                    context_course=ctx_course.title,
                )

        if has("admission", "apply", "enroll", "register", "join", "how to"):
            return ModelResult(
                "📝 To apply:\n1. Fill the Admission Inquiry form on the website (Contact section)\n2. Choose your course and program type (Regular / NAVTTC / Huawei)\n3. Our team will contact you within 24 hours\n4. Visit the campus with your CNIC & educational documents to complete enrollment\nOr call us / visit in person during working hours (Mon–Sat, 9:00 AM – 9:00 PM).",
                CONFIDENT, self.name, ["List all courses", "What are the fees?", "Contact & location", "NAVTTC programs"],
            )
        if has("contact", "address", "location", "phone", "email", "where", "reach", "map"):
            return ModelResult(
                "📍 CS Technologies Rawalpindi\n• Address: D-31, Near Jinnah Institute, D Block, Satellite Town, Rawalpindi\n• Phone/WhatsApp: 0337-0100454\n• Email: rwp@cstechnologies.com.pk\n• Working hours: Mon–Sat, 9:00 AM – 9:00 PM",
                CONFIDENT, self.name, ["How to apply?", "List all courses", "Class schedule", "NAVTTC programs"],
            )
        if has("instructor", "teacher", "staff", "faculty", "who teaches"):
            people = self.Instructor.objects.all()
            lines = [f"• {p.name} — {p.role}" for p in people]
            return ModelResult("👨‍🏫 Our instructors:\n" + "\n".join(lines), CONFIDENT, self.name, ["List all courses", "Certifications", "Contact & location"])
        # Single-word / short-phrase course matching — return only the exact course
        words_in_msg = [w for w in m.split() if len(w) > 1]
        if words_in_msg:
            courses = self.Course.objects.filter(is_active=True)
            scored = []
            for c in courses:
                title_lower = c.title.lower()
                score = 0
                for w in words_in_msg:
                    if title_lower.startswith(w):
                        score += 3
                    elif w in title_lower:
                        score += 1
                if score > 0:
                    scored.append((score, c))
            if scored:
                scored.sort(key=lambda x: x[0], reverse=True)
                best = scored[0][1]
                return ModelResult(
                    f"📚 **{best.title}**\n• Duration: {best.duration}\n• Fee: {best.fee}\n• Instructor: {best.instructor}\n\nAsk me about its syllabus, schedule, or how to apply!",
                    CONFIDENT, self.name, ["Syllabus", "Class schedule", "How to apply?", "What are the fees?"],
                    context_course=best.title,
                )

        if has("course", "program", "learn", "list", "what do you", "available", "offer"):
            for c in self.Course.objects.filter(is_active=True):
                if c.title.lower() in m:
                    return ModelResult(
                        f"📚 **{c.title}**\n• Duration: {c.duration}\n• Fee: {c.fee}\n• Instructor: {c.instructor}\n\nAsk me about its syllabus, schedule, or how to apply!",
                        CONFIDENT, self.name, ["Syllabus", "Class schedule", "How to apply?", "What are the fees?"],
                        context_course=c.title,
                    )
        if has("thank", "thanks", "shukria", "great", "awesome"):
            return ModelResult("You're welcome! 😊 Is there anything else I can help you with?", CONFIDENT, self.name, S)
        if has("navttc", "youth", "stipend", "free training", "government"):
            return ModelResult(
                "🏛️ NAVTTC Programs (Prime Minister's Youth Skills Programme):\n• Free 3–6 month digital skills courses\n• Eligibility: Age 18–40, Matric pass\n• Monthly stipend provided\n• Apply via our admission form (select 'NAVTTC' as program type) or visit the campus.\nWould you like me to share available NAVTTC courses?",
                CONFIDENT, self.name, ["How to apply?", "Class schedule", "Contact & location", "List all courses"],
            )
        if has("huawei", "hcia", "hcip", "ict academy"):
            certs = self.Certification.objects.filter(provider__icontains="huawei")
            names = ", ".join(c.name for c in certs) or "HCIA-Datacom, HCIA-Cloud, HCIA-AI"
            return ModelResult(
                f"🔌 Huawei ICT Academy at CS Technologies:\n• Tracks: {names}\n• HCIA (associate) → HCIP (professional) path\n• Discounted exam vouchers for enrolled students\n• Instructor-led classes + Huawei iLearning portal\nSelect 'Huawei ICT Academy' in the admission form to enroll.",
                CONFIDENT, self.name, ["Certifications", "What are the fees?", "How to apply?", "Class schedule"],
            )
        if has("certif", "certificate", "exam", "voucher", "cisco", "comptia", "ceh", "ccna"):
            rows = self.Certification.objects.all()
            lines = [f"• {c.name} ({c.provider}) — {c.fee}" for c in rows]
            return ModelResult(
                "📜 Certifications available:\n" + "\n".join(lines) + "\nIn-house certificates are included free with each course. International exam vouchers can be purchased at the listed fees.",
                CONFIDENT, self.name, ["How to apply?", "Huawei certifications", "List all courses", "Contact & location"],
            )
        if has("fee", "fees", "cost", "price", "charges", "how much"):
            courses = self.Course.objects.filter(is_active=True).order_by("fee")
            lines = [f"• {c.title}: {c.fee}" for c in courses[:8]]
            more = f"\n...and {courses.count() - 8} more courses." if courses.count() > 8 else ""
            return ModelResult(
                "💰 Course fees (top 8 by price):\n" + "\n".join(lines) + more + "\nInstallments & government subsidies available. NAVTTC programs are free with a stipend.",
                CONFIDENT, self.name, ["List all courses", "NAVTTC programs", "How to apply?", "Contact & location"],
            )
        if has("schedule", "timing", "timetable", "batch", "class time", "when"):
            rows = self.ScheduleItem.objects.all()[:6]
            lines = [f"• {r.day} {r.time}: {r.course} ({r.batch}, {r.room})" for r in rows]
            return ModelResult(
                "🗓️ Upcoming classes (first 6):\n" + "\n".join(lines) + "\nView the full weekly timetable on the Schedule section of the website. Morning & evening batches available.",
                CONFIDENT, self.name, ["How to apply?", "List all courses", "Contact & location", "NAVTTC programs"],
            )
        if has("admission", "apply", "enroll", "register", "join", "how to"):
            return ModelResult(
                "📝 To apply:\n1. Fill the Admission Inquiry form on the website (Contact section)\n2. Choose your course and program type (Regular / NAVTTC / Huawei)\n3. Our team will contact you within 24 hours\n4. Visit the campus with your CNIC & educational documents to complete enrollment\nOr call us / visit in person during working hours (Mon–Sat, 9:00 AM – 9:00 PM).",
                CONFIDENT, self.name, ["List all courses", "What are the fees?", "Contact & location", "NAVTTC programs"],
            )
        if has("contact", "address", "location", "phone", "email", "where", "reach", "map"):
            return ModelResult(
                "📍 CS Technologies Rawalpindi\n• Address: D-31, Near Jinnah Institute, D Block, Satellite Town, Rawalpindi\n• Phone/WhatsApp: 0337-0100454\n• Email: rwp@cstechnologies.com.pk\n• Working hours: Mon–Sat, 9:00 AM – 9:00 PM",
                CONFIDENT, self.name, ["How to apply?", "List all courses", "Class schedule", "NAVTTC programs"],
            )
        if has("instructor", "teacher", "staff", "faculty", "who teaches"):
            people = self.Instructor.objects.all()
            lines = [f"• {p.name} — {p.role}" for p in people]
            return ModelResult("👨‍🏫 Our instructors:\n" + "\n".join(lines), CONFIDENT, self.name, ["List all courses", "Certifications", "Contact & location"])
        # Single-word / short-phrase course matching — return only the exact course
        words_in_msg = [w for w in m.split() if len(w) > 1]
        if words_in_msg:
            courses = self.Course.objects.filter(is_active=True)
            scored = []
            for c in courses:
                title_lower = c.title.lower()
                score = 0
                for w in words_in_msg:
                    if title_lower.startswith(w):
                        score += 3
                    elif w in title_lower:
                        score += 1
                if score > 0:
                    scored.append((score, c))
            if scored:
                scored.sort(key=lambda x: x[0], reverse=True)
                best = scored[0][1]
                return ModelResult(
                    f"📚 **{best.title}**\n• Duration: {best.duration}\n• Fee: {best.fee}\n• Instructor: {best.instructor}\n\nAsk me about its syllabus, schedule, or how to apply!",
                    CONFIDENT, self.name, ["Syllabus", "Class schedule", "How to apply?", "What are the fees?"],
                )

        if has("course", "program", "learn", "list", "what do you", "available", "offer"):
            for c in self.Course.objects.filter(is_active=True):
                if c.title.lower() in m:
                    return ModelResult(
                        f"📚 **{c.title}**\n• Duration: {c.duration}\n• Fee: {c.fee}\n• Instructor: {c.instructor}\n\nAsk me about its syllabus, schedule, or how to apply!",
                        CONFIDENT, self.name, ["Syllabus", "Class schedule", "How to apply?", "What are the fees?"],
                    )
            courses = self.Course.objects.filter(is_active=True)
            cats = {}
            for c in courses:
                cats.setdefault(c.category, []).append(c.title)
            lines = [f"• {cat.title()}: {', '.join(titles[:3])}{'...' if len(titles) > 3 else ''}" for cat, titles in cats.items()]
            return ModelResult(
                f"📚 We offer {courses.count()} courses across {len(cats)} categories:\n" + "\n".join(lines) + "\nAsk me about a specific course name for details, or say 'fees' for pricing.",
                CONFIDENT, self.name, ["What are the fees?", "How to apply?", "Class schedule", "NAVTTC programs"],
            )

        return ModelResult(FALLBACK_REPLY, FALLBACK, self.name, S)

    def _suggestions(self):
        return ["List all courses", "What are the fees?", "Class schedule", "How to apply?", "NAVTTC programs", "Huawei certifications", "Contact & location"]


# ── 2. Local Template Model (always works — smart fallback) ──
class LocalTemplateModel(BaseChatModel):
    name = "local-template"

    def __init__(self):
        from .models import Course, Certification, Instructor

        self.Course = Course
        self.Certification = Certification
        self.Instructor = Instructor

    def respond(self, message, rag_context=None, context=None):
        m = message.strip().lower()
        courses = self.Course.objects.filter(is_active=True)
        certs = self.Certification.objects.all()
        instructors = self.Instructor.objects.all()

        words = set(m.replace(",", " ").replace(".", " ").replace("?", " ").split())
        matched_courses = [c for c in courses if any(w in c.title.lower() for w in words if len(w) > 3)]
        if matched_courses:
            c = matched_courses[0]
            return ModelResult(
                f"📚 {c.title} — {c.duration}, {c.level}, {c.fee}. Instructor: {c.instructor}. Syllabus covers: {', '.join(c.syllabus[:4])}. Would you like to enroll?",
                CONFIDENT, self.name, ["How to apply?", "What are the fees?", "Class schedule"],
            )

        matched_certs = [c for c in certs if any(w in c.name.lower() for w in words if len(w) > 3)]
        if matched_certs:
            c = matched_certs[0]
            return ModelResult(
                f"📜 {c.name} by {c.provider} — exam fee: {c.fee}, mode: {c.mode}. We offer prep courses for this certification. Ask about related courses!",
                CONFIDENT, self.name, ["List all courses", "How to apply?", "What are the fees?"],
            )

        category_map = {
            "programming": "Programming", "web": "Web Development", "networking": "Networking",
            "security": "Cybersecurity", "design": "Graphics & Design", "office": "Office & Freelancing",
        }
        for key, label in category_map.items():
            if key in m or label.lower() in m:
                cat_courses = courses.filter(category=key)
                if cat_courses.exists():
                    titles = ", ".join(c.title for c in cat_courses[:5])
                    return ModelResult(
                        f"📚 {label} courses: {titles}{'...' if cat_courses.count() > 5 else ''}. We have {cat_courses.count()} courses in this category. Want details on any specific one?",
                        CONFIDENT, self.name, ["What are the fees?", "How to apply?", "Class schedule"],
                    )

        topics = []
        if any(w in m for w in ["job", "career", "placement", "hire", "work"]):
            topics.append("We have a 98% placement rate with a dedicated placement cell and alumni network. Our graduates work at top companies in Pakistan and abroad.")
        if any(w in m for w in ["lab", "facility", "equipment", "campus"]):
            topics.append("Our campus features modern computer labs, high-speed internet, projectors, and AC rooms — all designed for hands-on learning.")
        if any(w in m for w in ["online", "remote", "distance"]):
            online_count = courses.filter(mode="online").count() + courses.filter(mode="both").count()
            topics.append(f"We offer {online_count} courses available online or in hybrid mode.")
        if any(w in m for w in ["discount", "scholarship", "financial", "installment"]):
            topics.append("We offer fee installments, government subsidies, and NAVTTC free programs with stipends.")
        if topics:
            return ModelResult("\n".join(topics), CONFIDENT, self.name, ["List all courses", "How to apply?", "Contact & location"])

        return ModelResult(
            f"I can help you explore our {courses.count()} courses, {certs.count()} certifications, and {instructors.count()} expert instructors. Try asking about a specific topic like 'Python', 'cybersecurity', 'web development', or say 'list all courses'.",
            CONFIDENT, self.name, ["List all courses", "What are the fees?", "How to apply?"],
        )


# ── 2b. RAG Model (retrieval-augmented — no API call needed) ──
class RAGModel(BaseChatModel):
    """Retrieval-Augmented Generation model — no external API call needed.

    Uses the RAG engine to retrieve relevant documents and constructs
    a response from the top results. Placed after the rule-based model
    in the chain — if the rule-based model falls back, RAG tries to
    find relevant documents and construct an answer without calling
    any external API.
    """
    name = "rag"

    def __init__(self):
        from .rag import RAGEngine
        self.rag = RAGEngine

    def is_available(self):
        return True

    def respond(self, message, rag_context=None, context=None):
        results = self.rag.get_instance().retrieve(message, top_k=3)
        if not results or results[0].score < 0.05:
            raise RuntimeError("RAG: no relevant documents found")

        top = results[0]
        doc = top.document

        if doc.type == "course":
            meta = doc.metadata
            reply = (
                f"📚 {doc.title}\n"
                f"• Category: {meta.get('category', 'N/A')}\n"
                f"• Duration: {meta.get('duration', 'N/A')}\n"
                f"• Level: {meta.get('level', 'N/A')}\n"
                f"• Fee: {meta.get('fee', 'N/A')}\n"
                f"• Mode: {meta.get('mode', 'N/A')}\n"
                f"• Instructor: {meta.get('instructor', 'N/A')}\n"
                f"Would you like to enroll or know more?"
            )
        elif doc.type == "certification":
            meta = doc.metadata
            reply = (
                f"📜 {doc.title}\n"
                f"• Provider: {meta.get('provider', 'N/A')}\n"
                f"• Fee: {meta.get('fee', 'N/A')}\n"
                f"• Mode: {meta.get('mode', 'N/A')}"
            )
        elif doc.type == "instructor":
            meta = doc.metadata
            reply = f"👨‍🏫 {doc.title} — {meta.get('role', 'Instructor')}"
            if meta.get("certs"):
                reply += f"\n• Certifications: {meta['certs']}"
        elif doc.type == "schedule":
            meta = doc.metadata
            reply = f"🗓️ {doc.title}\n• Batch: {meta.get('batch', 'N/A')}"
        elif doc.type == "program":
            reply = doc.content
        else:
            reply = doc.content

        if len(results) > 1 and results[1].score > 0.05:
            reply += f"\n\nRelated: {results[1].document.title}"

        return ModelResult(reply, CONFIDENT, self.name, [
            "How to apply?", "What are the fees?", "Class schedule", "List all courses"
        ])


# ── 3. OpenAI GPT Model ────────────────────────────────────
class OpenAIModel(BaseChatModel):
    name = "openai"

    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY not set")

        try:
            import openai
        except ImportError:
            raise RuntimeError("openai package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else self._build_context(Course, Certification, Instructor)
        client = openai.OpenAI(api_key=self.api_key)

        resp = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer questions using this context:\n\n{context}\n\nKeep replies concise (under 200 words). Use emojis sparingly."},
                {"role": "user", "content": message},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        reply = resp.choices[0].message.content.strip()
        return ModelResult(reply, CONFIDENT, self.name)

    def _build_context(self, Course, Certification, Instructor):
        courses = Course.objects.filter(is_active=True)
        lines = [f"- {c.title} ({c.category}, {c.duration}, {c.fee})" for c in courses[:20]]
        certs = [f"- {c.name} by {c.provider}" for c in Certification.objects.all()[:10]]
        inst = [f"- {i.name}: {i.role}" for i in Instructor.objects.all()]
        return f"Courses (showing 20 of {courses.count()}):\n" + "\n".join(lines) + f"\n\nCertifications:\n" + "\n".join(certs) + f"\n\nInstructors:\n" + "\n".join(inst)


# ── 4. Google Gemini Model ─────────────────────────────────
class GeminiModel(BaseChatModel):
    name = "gemini"

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY", "")
        self.model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("GEMINI_API_KEY not set")

        try:
            import google.generativeai as genai
        except ImportError:
            raise RuntimeError("google-generativeai package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else OpenAIModel()._build_context(Course, Certification, Instructor)
        genai.configure(api_key=self.api_key)
        model = genai.GenerativeModel(self.model)
        prompt = f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer using this context:\n\n{context}\n\nQuestion: {message}\n\nKeep the reply concise (under 200 words)."
        resp = model.generate_content(prompt)
        reply = resp.text.strip()
        return ModelResult(reply, CONFIDENT, self.name)


# ── 5. Anthropic Claude Model ──────────────────────────────
class ClaudeModel(BaseChatModel):
    name = "claude"

    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY", "")
        self.model = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-20241022")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("ANTHROPIC_API_KEY not set")

        try:
            import anthropic
        except ImportError:
            raise RuntimeError("anthropic package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else OpenAIModel()._build_context(Course, Certification, Instructor)
        client = anthropic.Anthropic(api_key=self.api_key)

        resp = client.messages.create(
            model=self.model,
            max_tokens=300,
            messages=[{"role": "user", "content": f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer using this context:\n\n{context}\n\nQuestion: {message}\n\nKeep the reply concise (under 200 words)."}],
        )
        reply = resp.content[0].text.strip()
        return ModelResult(reply, CONFIDENT, self.name)


# ── 6. DeepSeek Model ──────────────────────────────────────
class DeepSeekModel(BaseChatModel):
    name = "deepseek"

    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY", "")
        self.model = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("DEEPSEEK_API_KEY not set")

        try:
            import openai
        except ImportError:
            raise RuntimeError("openai package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else OpenAIModel()._build_context(Course, Certification, Instructor)
        client = openai.OpenAI(api_key=self.api_key, base_url="https://api.deepseek.com/v1")

        resp = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer using this context:\n\n{context}\n\nKeep replies concise (under 200 words)."},
                {"role": "user", "content": message},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        reply = resp.choices[0].message.content.strip()
        return ModelResult(reply, CONFIDENT, self.name)


# ── 7. Groq Model (Llama 3.3 — fast inference) ─────────────
class GroqModel(BaseChatModel):
    name = "groq"

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY", "")
        self.model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("GROQ_API_KEY not set")

        try:
            import openai
        except ImportError:
            raise RuntimeError("openai package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else OpenAIModel()._build_context(Course, Certification, Instructor)
        client = openai.OpenAI(api_key=self.api_key, base_url="https://api.groq.com/openai/v1")

        resp = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer using this context:\n\n{context}\n\nKeep replies concise (under 200 words)."},
                {"role": "user", "content": message},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        reply = resp.choices[0].message.content.strip()
        return ModelResult(reply, CONFIDENT, self.name)


# ── 8. Mistral Model ────────────────────────────────────────
class MistralModel(BaseChatModel):
    name = "mistral"

    def __init__(self):
        self.api_key = os.getenv("MISTRAL_API_KEY", "")
        self.model = os.getenv("MISTRAL_MODEL", "mistral-large-latest")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("MISTRAL_API_KEY not set")

        try:
            from mistralai import Mistral
        except ImportError:
            raise RuntimeError("mistralai package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else OpenAIModel()._build_context(Course, Certification, Instructor)
        client = Mistral(api_key=self.api_key)

        resp = client.chat.complete(
            model=self.model,
            messages=[
                {"role": "system", "content": f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer using this context:\n\n{context}\n\nKeep replies concise (under 200 words)."},
                {"role": "user", "content": message},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        reply = resp.choices[0].message.content.strip()
        return ModelResult(reply, CONFIDENT, self.name)


# ── 9. Together AI Model (Llama via Together) ──────────────
class TogetherModel(BaseChatModel):
    name = "together"

    def __init__(self):
        self.api_key = os.getenv("TOGETHER_API_KEY", "")
        self.model = os.getenv("TOGETHER_MODEL", "meta-llama/Llama-3.3-70B-Instruct-Turbo")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("TOGETHER_API_KEY not set")

        try:
            import openai
        except ImportError:
            raise RuntimeError("openai package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else OpenAIModel()._build_context(Course, Certification, Instructor)
        client = openai.OpenAI(api_key=self.api_key, base_url="https://api.together.xyz/v1")

        resp = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer using this context:\n\n{context}\n\nKeep replies concise (under 200 words)."},
                {"role": "user", "content": message},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        reply = resp.choices[0].message.content.strip()
        return ModelResult(reply, CONFIDENT, self.name)


# ── 10. Cohere Model ───────────────────────────────────────
class CohereModel(BaseChatModel):
    name = "cohere"

    def __init__(self):
        self.api_key = os.getenv("COHERE_API_KEY", "")
        self.model = os.getenv("COHERE_MODEL", "command-r-plus")

    def is_available(self):
        return bool(self.api_key)

    def respond(self, message, rag_context=None, context=None):
        if not self.api_key:
            raise RuntimeError("COHERE_API_KEY not set")

        try:
            import cohere
        except ImportError:
            raise RuntimeError("cohere package not installed")

        from .models import Course, Certification, Instructor

        context = rag_context if rag_context else OpenAIModel()._build_context(Course, Certification, Instructor)
        client = cohere.Client(api_key=self.api_key)

        resp = client.chat(
            model=self.model,
            message=message,
            preamble=f"You are a helpful assistant for CS Technologies Rawalpindi, an IT training institute. Answer using this context:\n\n{context}\n\nKeep replies concise (under 200 words).",
            max_tokens=300,
            temperature=0.7,
        )
        reply = resp.text.strip()
        return ModelResult(reply, CONFIDENT, self.name)


# ── Model Chain ────────────────────────────────────────────
class ModelChain:
    """Try models in order. If one fails, instantly try the next.

    The rule-based model is always first. If it returns a low-confidence
    "fallback" response, AI models are tried to generate a better answer.
    The local-template model is always last as a guaranteed fallback.
    """

    def __init__(self):
        self.models = [
            RuleBasedModel(),
            RAGModel(),
            OpenAIModel(),
            GeminiModel(),
            ClaudeModel(),
            DeepSeekModel(),
            GroqModel(),
            MistralModel(),
            TogetherModel(),
            CohereModel(),
            LocalTemplateModel(),
        ]

    def respond(self, message, context=None):
        """Return (reply, model_name, suggestions, tried_models, sources, context_course).

        Uses the RAG engine to retrieve relevant context before calling
        models. The context is passed to AI models to augment their prompts.
        """
        from .rag import RAGEngine

        tried = []
        rule_result = None
        sources = []
        context_course = None

        try:
            rag_engine = RAGEngine.get_instance()
            _, sources = rag_engine.build_context(message, top_k=5)
        except Exception as e:
            logger.warning("RAG context build failed: %s", e)

        rag_context = "\n\n".join(
            f"[{s['type']}] {s['title']}" for s in sources
        ) if sources else None

        for model in self.models:
            if not model.is_available():
                tried.append((model.name, "skipped (not configured)"))
                continue
            try:
                result = model.respond(message, rag_context=rag_context, context=context)
                tried.append((model.name, "ok"))
                if model.name == "rule-based":
                    rule_result = result
                    if result.confidence == CONFIDENT:
                        return result.reply, result.model, result.suggestions, tried, sources, result.context_course
                else:
                    if result.confidence == CONFIDENT:
                        return result.reply, result.model, result.suggestions, tried, sources, result.context_course
            except Exception as e:
                logger.warning("Chat model %s failed: %s", model.name, e)
                tried.append((model.name, f"failed: {e}"))

        if rule_result and rule_result.confidence == FALLBACK:
            return rule_result.reply, rule_result.model, rule_result.suggestions, tried, sources, rule_result.context_course

        return (
            "I'm here to help with courses, fees, schedule, admissions, and more. Could you rephrase your question?",
            "emergency-fallback",
            ["List all courses", "What are the fees?", "How to apply?", "Contact & location"],
            tried,
            sources,
            None,
        )