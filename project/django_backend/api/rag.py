"""RAG (Retrieval-Augmented Generation) engine for the chatbot.

Builds a document index from all institute data (courses, certifications,
instructors, schedule, programs, FAQs) and retrieves the most relevant
chunks for a given query using TF-IDF cosine similarity.

No external dependencies required — pure Python implementation.
"""
import math
import re
import logging
from dataclasses import dataclass, field
from typing import List, Dict, Tuple

logger = logging.getLogger(__name__)

STOPWORDS = frozenset(
    "a an the and or but in on at to for of is are was were be been being "
    "this that these those it its as with from by about how what when where "
    "which who whom why do does did can could should would will may might "
    "i you he she we they me him her us them my your his our their not no "
    "if so than then else just also only more most some any all each every "
    "into onto over under again further here there out up down off".split()
)


@dataclass
class Document:
    """A single retrievable document chunk."""
    id: str
    type: str
    title: str
    content: str
    metadata: dict = field(default_factory=dict)


@dataclass
class RetrievalResult:
    """Result of a retrieval query."""
    document: Document
    score: float


class RAGEngine:
    """TF-IDF based RAG engine.

    Builds an in-memory document index from Django models and retrieves
    the most relevant chunks for a given query. The index is cached as
    a singleton and rebuilt on demand.
    """

    _instance = None

    @classmethod
    def get_instance(cls):
        """Singleton accessor — avoids rebuilding the index on every request."""
        if cls._instance is None:
            cls._instance = cls()
            cls._instance.build()
        return cls._instance

    def __init__(self):
        self.documents: List[Document] = []
        self.vocabulary: Dict[str, int] = {}
        self.idf: Dict[str, float] = {}
        self.doc_vectors: List[Dict[str, float]] = []
        self._built = False

    def build(self):
        """Build the document index from the database."""
        self.documents = []
        self._build_course_docs()
        self._build_certification_docs()
        self._build_instructor_docs()
        self._build_schedule_docs()
        self._build_program_docs()
        self._build_info_docs()
        self._build_tfidf_index()
        self._built = True
        logger.info(
            "RAG index built: %d documents, %d vocabulary terms",
            len(self.documents), len(self.vocabulary),
        )

    def rebuild(self):
        """Force a rebuild of the index."""
        self.build()

    @property
    def doc_count(self):
        return len(self.documents)

    @property
    def vocab_count(self):
        return len(self.vocabulary)

    # ── Document builders ────────────────────────────────────

    def _build_course_docs(self):
        from .models import Course
        for c in Course.objects.filter(is_active=True):
            syllabus = ", ".join(c.syllabus) if c.syllabus else ""
            projects = ", ".join(c.projects) if c.projects else ""
            requirements = ", ".join(c.requirements) if c.requirements else ""
            content = (
                f"Course: {c.title}. Category: {c.category}. "
                f"Duration: {c.duration}. Level: {c.level}. "
                f"Fee: {c.fee}. Mode: {c.mode}. Instructor: {c.instructor}. "
                f"Syllabus: {syllabus}. Requirements: {requirements}. "
                f"Certification: {c.certification}. Projects: {projects}."
            )
            self.documents.append(Document(
                id=f"course-{c.id}",
                type="course",
                title=c.title,
                content=content,
                metadata={
                    "category": c.category,
                    "duration": c.duration,
                    "fee": c.fee,
                    "level": c.level,
                    "mode": c.mode,
                    "instructor": c.instructor,
                },
            ))

    def _build_certification_docs(self):
        from .models import Certification
        for c in Certification.objects.all():
            content = (
                f"Certification: {c.name}. Provider: {c.provider}. "
                f"Fee: {c.fee}. Mode: {c.mode}."
            )
            self.documents.append(Document(
                id=f"cert-{c.id}",
                type="certification",
                title=c.name,
                content=content,
                metadata={"provider": c.provider, "fee": c.fee, "mode": c.mode},
            ))

    def _build_instructor_docs(self):
        from .models import Instructor
        for i in Instructor.objects.all():
            certs = ", ".join(i.certs) if i.certs else ""
            content = f"Instructor: {i.name}. Role: {i.role}. Certifications: {certs}."
            self.documents.append(Document(
                id=f"instructor-{i.id}",
                type="instructor",
                title=i.name,
                content=content,
                metadata={"role": i.role, "certs": certs},
            ))

    def _build_schedule_docs(self):
        from .models import ScheduleItem
        for s in ScheduleItem.objects.all():
            content = (
                f"Schedule: {s.course}. Day: {s.day}. Time: {s.time}. "
                f"Instructor: {s.instructor}. Room: {s.room}. "
                f"Batch: {s.batch}. Program: {s.program}. Status: {s.status}."
            )
            self.documents.append(Document(
                id=f"schedule-{s.id}",
                type="schedule",
                title=f"{s.course} — {s.day} {s.time}",
                content=content,
                metadata={"day": s.day, "time": s.time, "batch": s.batch},
            ))

    def _build_program_docs(self):
        """Static program information documents."""
        self.documents.append(Document(
            id="program-navttc",
            type="program",
            title="NAVTTC Programs",
            content=(
                "NAVTTC Programs (Prime Minister's Youth Skills Programme): "
                "Free 3-6 month digital skills courses. "
                "Eligibility: Age 18-40, Matric pass. "
                "Monthly stipend provided. "
                "Apply via the admission form (select 'NAVTTC' as program type) "
                "or visit the campus. Courses include Web Development, "
                "Graphic Design, Digital Marketing, IT Basics, Office Automation, "
                "and more."
            ),
            metadata={"provider": "Government of Pakistan"},
        ))
        self.documents.append(Document(
            id="program-huawei",
            type="program",
            title="Huawei ICT Academy",
            content=(
                "Huawei ICT Academy at CS Technologies: "
                "HCIA (associate) tracks: Datacom, Cloud, AI, Security. "
                "HCIP (professional) advanced tracks. "
                "Discounted exam vouchers for enrolled students. "
                "Instructor-led classes + Huawei iLearning portal. "
                "Select 'Huawei ICT Academy' in the admission form to enroll."
            ),
            metadata={"provider": "Huawei"},
        ))

    def _build_info_docs(self):
        """Static institute information documents."""
        self.documents.append(Document(
            id="info-admission",
            type="info",
            title="Admission Process",
            content=(
                "Admission Process: "
                "1. Fill the Admission Inquiry form on the website (Contact section) "
                "or the full Application form (Enroll section). "
                "2. Choose your course and program type (Regular / NAVTTC / Huawei). "
                "3. Our team will contact you within 24 hours. "
                "4. Visit the campus with your CNIC & educational documents "
                "to complete enrollment. "
                "Working hours: Mon-Sat, 8 AM - 8 PM."
            ),
        ))
        self.documents.append(Document(
            id="info-contact",
            type="info",
            title="Contact & Location",
            content=(
                "CS Technologies Rawalpindi. "
                "Address: [Your Street], Rawalpindi, Pakistan. "
                "Phone: +92 3XX XXXXXXX. "
                "Email: info@cstechnologies-rwp.example. "
                "Working hours: Monday to Saturday, 8:00 AM - 8:00 PM."
            ),
        ))
        self.documents.append(Document(
            id="info-about",
            type="info",
            title="About CS Technologies",
            content=(
                "CS Technologies Rawalpindi is an IT training institute "
                "offering 50+ courses in Programming, Web Development, "
                "Networking, Cybersecurity, Graphics/Design, and "
                "Office/Freelancing. We have certified instructors, "
                "modern computer labs, 98% placement rate, and "
                "partnerships with NAVTTC and Huawei ICT Academy."
            ),
        ))
        self.documents.append(Document(
            id="info-fees",
            type="info",
            title="Fee Structure & Payment",
            content=(
                "Fee Structure: Course fees vary by course. "
                "Installments available (2 or 3 installments). "
                "NAVTTC programs are free with monthly stipend. "
                "Huawei certification exam vouchers available at "
                "discounted rates. Full payment, 2 installments, and "
                "3 installments options."
            ),
        ))
        self.documents.append(Document(
            id="info-placement",
            type="info",
            title="Job Placement & Career",
            content=(
                "Job Placement: 98% placement rate. "
                "Dedicated placement cell and alumni network. "
                "Graduates work at top companies in Pakistan and abroad. "
                "Career counseling and interview preparation included "
                "with courses."
            ),
        ))
        self.documents.append(Document(
            id="info-facilities",
            type="info",
            title="Campus & Facilities",
            content=(
                "Campus Facilities: Modern computer labs, high-speed "
                "internet, projectors, AC rooms, dedicated lab assistants. "
                "Both onsite and online classes available. "
                "Hybrid mode (onsite + online) for most courses."
            ),
        ))

    # ── TF-IDF Index ─────────────────────────────────────────

    def _tokenize(self, text: str) -> List[str]:
        """Tokenize: lowercase, split on non-alphanumeric, remove stopwords."""
        tokens = re.findall(r"[a-z0-9]+", text.lower())
        return [t for t in tokens if t not in STOPWORDS and len(t) > 1]

    def _build_tfidf_index(self):
        """Build TF-IDF index from documents."""
        doc_tokens = []
        df: Dict[str, int] = {}
        for doc in self.documents:
            tokens = self._tokenize(doc.content + " " + doc.title)
            doc_tokens.append(tokens)
            for t in set(tokens):
                df[t] = df.get(t, 0) + 1

        self.vocabulary = {t: i for i, t in enumerate(sorted(df.keys()))}

        N = len(self.documents)
        self.idf = {t: math.log(1 + N / (1 + d)) for t, d in df.items()}

        self.doc_vectors = []
        for tokens in doc_tokens:
            vec: Dict[str, float] = {}
            tf: Dict[str, int] = {}
            for t in tokens:
                tf[t] = tf.get(t, 0) + 1
            for t, count in tf.items():
                vec[t] = (1 + math.log(count)) * self.idf.get(t, 0)
            self.doc_vectors.append(vec)

    def _cosine_similarity(
        self, vec_a: Dict[str, float], vec_b: Dict[str, float]
    ) -> float:
        """Compute cosine similarity between two sparse vectors."""
        if not vec_a or not vec_b:
            return 0.0
        common = set(vec_a.keys()) & set(vec_b.keys())
        dot = sum(vec_a[t] * vec_b[t] for t in common)
        mag_a = math.sqrt(sum(v * v for v in vec_a.values()))
        mag_b = math.sqrt(sum(v * v for v in vec_b.values()))
        if mag_a == 0 or mag_b == 0:
            return 0.0
        return dot / (mag_a * mag_b)

    # ── Retrieval ────────────────────────────────────────────

    def retrieve(self, query: str, top_k: int = 5) -> List[RetrievalResult]:
        """Retrieve top-K relevant documents for a query."""
        if not self._built:
            self.build()
        if not self.documents:
            return []

        tokens = self._tokenize(query)
        if not tokens:
            return []
        tf: Dict[str, int] = {}
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1
        query_vec: Dict[str, float] = {}
        for t, count in tf.items():
            query_vec[t] = (1 + math.log(count)) * self.idf.get(t, 0)

        results = []
        for i, doc_vec in enumerate(self.doc_vectors):
            score = self._cosine_similarity(query_vec, doc_vec)
            if score > 0:
                results.append(RetrievalResult(self.documents[i], score))

        results.sort(key=lambda r: r.score, reverse=True)
        return results[:top_k]

    def build_context(
        self, query: str, top_k: int = 5
    ) -> Tuple[str, List[dict]]:
        """Build RAG context for the AI prompt.

        Returns:
            (context_string, sources)
        """
        results = self.retrieve(query, top_k)
        if not results:
            return "", []

        context_parts = []
        sources = []
        for r in results:
            context_parts.append(
                f"[{r.document.type}] {r.document.content}"
            )
            sources.append({
                "type": r.document.type,
                "title": r.document.title,
                "score": round(r.score, 4),
            })

        context = "\n\n".join(context_parts)
        return context, sources