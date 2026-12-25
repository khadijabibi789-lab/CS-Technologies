"""Seed the database with comprehensive course catalog, certifications, schedule.

Run:  python manage.py seed
Safe to re-run — clears existing content rows first (not inquiries/subscribers).
"""
from django.core.management.base import BaseCommand

from api.models import (
    Certification,
    Course,
    GalleryImage,
    Instructor,
    ScheduleItem,
    Testimonial,
)

C = "CS Technologies Certificate of Completion"


def course(title, cat, icon, dur, lvl, fee, mode, instr, syll, reqs, cert=C, proj=None, content=None):
    return dict(
        title=title, category=cat, icon=icon, duration=dur, level=lvl, fee=fee,
        mode=mode, instructor=instr, syllabus=syll, requirements=reqs,
        certification=cert, projects=proj or [], content=content or [],
    )


COURSES = [
    course("Android App Development", "programming", "fa-solid fa-mobile-screen-button", "3 months", "intermediate", "PKR 20,000", "both", "Mr. Jahanzeb Afsar",
           ["Android Studio & Kotlin", "UI design & XML layouts", "Activities & fragments", "RecyclerView & adapters", "API integration (Retrofit)", "Firebase & push notifications", "Google Play deployment"],
           ["Basic programming knowledge"],
           cert=C + " — Android App Development",
           proj=["E-commerce app", "Weather app", "Chat app with Firebase", "News reader app"],
           content=[
               {"module": "Module 1: Introduction & Setup", "topics": ["Android architecture overview", "Installing Android Studio & SDK", "Kotlin basics: variables, functions, classes", "First Hello World app"]},
               {"module": "Module 2: UI Design & Layouts", "topics": ["XML layouts: Linear, Relative, Constraint", "Views & ViewGroups", "Material Design components", "Responsive layouts for multiple screens"]},
               {"module": "Module 3: Activities & Fragments", "topics": ["Activity lifecycle", "Intents & navigation", "Fragments & FragmentManager", "Shared preferences & data storage"]},
               {"module": "Module 4: RecyclerView & Adapters", "topics": ["RecyclerView implementation", "Custom adapters & ViewHolders", "List & Grid layouts", "Item click listeners & actions"]},
               {"module": "Module 5: API & Backend Integration", "topics": ["REST API concepts", "Retrofit & OkHttp", "JSON parsing with Gson", "Error handling & loading states"]},
               {"module": "Module 6: Firebase & Deployment", "topics": ["Firebase Authentication", "Firestore database", "Push notifications (FCM)", "Google Play Store publishing"]},
           ]),
    course("Data Analytics Course", "programming", "fa-solid fa-chart-line", "3 months", "intermediate", "PKR 18,000", "both", "Engr. Aamir Jamil",
           ["Excel for analytics", "Python (Pandas, NumPy)", "Data visualization (Matplotlib, Seaborn)", "Power BI & dashboards", "SQL for data analysis", "Statistical analysis", "Real-world data projects"],
           ["Basic computer knowledge"],
           cert=C + " — Data Analytics",
           proj=["Sales dashboard", "Customer segmentation analysis", "Financial data report", "Power BI dashboard"],
           content=[
               {"module": "Module 1: Excel for Analytics", "topics": ["Advanced formulas & functions", "Pivot tables & charts", "Data cleaning & formatting", "VLOOKUP, HLOOKUP, INDEX-MATCH"]},
               {"module": "Module 2: Python for Data", "topics": ["Python basics for analysts", "NumPy arrays & operations", "Pandas DataFrames", "Data cleaning with Pandas"]},
               {"module": "Module 3: Data Visualization", "topics": ["Matplotlib charts & plots", "Seaborn statistical plots", "Custom styling & themes", "Interactive plots"]},
               {"module": "Module 4: Power BI", "topics": ["Power BI Desktop & Service", "DAX formulas", "Interactive dashboards", "Data modeling & relationships"]},
               {"module": "Module 5: SQL & Statistics", "topics": ["SQL queries & joins", "Aggregation & window functions", "Descriptive statistics", "Hypothesis testing basics"]},
               {"module": "Module 6: Real-World Projects", "topics": ["End-to-end data pipeline", "Business intelligence dashboard", "Statistical analysis report", "Presentation & storytelling"]},
           ]),
    course("Full Stack Web Development", "web", "fa-solid fa-code", "6 months", "mixed", "PKR 25,000", "both", "Mr. Jahanzeb Afsar",
           ["HTML5 & CSS3", "JavaScript ES6+", "Tailwind & Bootstrap", "React.js", "Node.js & Express", "MongoDB & SQL", "JWT auth & deployment"],
           ["Basic computer skills"],
           cert=C + " — Full Stack Web Development",
           proj=["E-commerce platform", "Social media app", "Blog with CMS", "Real-time chat app"],
           content=[
               {"module": "Module 1: HTML5 & CSS3", "topics": ["Semantic HTML structure", "CSS selectors & specificity", "Flexbox & Grid layout", "Responsive design & media queries"]},
               {"module": "Module 2: JavaScript ES6+", "topics": ["Variables, functions, scope", "DOM manipulation & events", "Promises & async/await", "ES6 modules & classes"]},
               {"module": "Module 3: Frontend Frameworks", "topics": ["Tailwind CSS utility classes", "Bootstrap components", "React.js components & hooks", "State management (Context/Redux)"]},
               {"module": "Module 4: Backend with Node.js", "topics": ["Node.js & npm basics", "Express.js routing & middleware", "REST API design", "Authentication & JWT"]},
               {"module": "Module 5: Databases", "topics": ["MongoDB & Mongoose ODM", "CRUD operations", "SQL basics (MySQL/PostgreSQL)", "Database relationships & indexing"]},
               {"module": "Module 6: Deployment & DevOps", "topics": ["Git & GitHub workflow", "Environment variables & config", "Deploy to Vercel/Heroku", "Docker basics & CI/CD"]},
           ]),
    course("Cyber Security Course", "security", "fa-solid fa-shield-halved", "4 months", "intermediate", "PKR 22,000", "both", "Mr. Huzaifa",
           ["Security fundamentals", "Network security & firewalls", "Threats & vulnerabilities", "Security tools (Nmap, Wireshark, Metasploit)", "Cryptography & encryption", "Incident response", "Ethical hacking basics"],
           ["Basic IT & networking knowledge"],
           cert=C + " — Cyber Security",
           proj=["Network vulnerability scan", "Wireshark traffic analysis", "Penetration test report", "Security audit checklist"],
           content=[
               {"module": "Module 1: Security Fundamentals", "topics": ["CIA triad & security principles", "Types of threats & attacks", "Security policies & compliance", "Risk assessment & management"]},
               {"module": "Module 2: Network Security", "topics": ["OSI & TCP/IP model", "Firewalls & IDS/IPS", "Network segmentation & VPNs", "Secure network architecture"]},
               {"module": "Module 3: Threats & Vulnerabilities", "topics": ["Malware analysis", "Vulnerability scanning", "Social engineering & phishing", "Web application vulnerabilities (OWASP Top 10)"]},
               {"module": "Module 4: Security Tools", "topics": ["Nmap for network discovery", "Wireshark for packet analysis", "Metasploit framework", "Burp Suite for web testing"]},
               {"module": "Module 5: Cryptography", "topics": ["Symmetric & asymmetric encryption", "Hashing & digital signatures", "PKI & certificates", "SSL/TLS protocols"]},
               {"module": "Module 6: Ethical Hacking & Response", "topics": ["Penetration testing methodology", "Incident response process", "Digital forensics basics", "Security hardening best practices"]},
           ]),
    course("AI Professional Course", "programming", "fa-solid fa-brain", "6 months", "advanced", "PKR 35,000", "both", "Ms. Ayesha Batool",
           ["Python for AI", "Math & statistics for ML", "Machine learning (Scikit-learn)", "Deep learning (TensorFlow/Keras)", "NLP & computer vision", "AI model deployment", "Real-world AI projects"],
           ["Python basics", "Math/statistics fundamentals"],
           cert=C + " — AI Professional",
           proj=["Image classifier", "NLP chatbot", "Recommendation system", "AI-powered web app"],
           content=[
               {"module": "Module 1: Python for AI", "topics": ["Python environment & Jupyter", "NumPy & Pandas for AI", "Matplotlib & data exploration", "Virtual environments & packages"]},
               {"module": "Module 2: Math for ML", "topics": ["Linear algebra & matrices", "Calculus & gradients", "Probability & statistics", "Optimization & gradient descent"]},
               {"module": "Module 3: Machine Learning", "topics": ["Supervised vs unsupervised learning", "Scikit-learn workflows", "Regression & classification", "Model evaluation & tuning", "Cross-validation & metrics"]},
               {"module": "Module 4: Deep Learning", "topics": ["Neural networks fundamentals", "TensorFlow & Keras basics", "CNNs for image processing", "RNNs & LSTMs for sequences", "Transfer learning"]},
               {"module": "Module 5: NLP & Computer Vision", "topics": ["Text preprocessing & tokenization", "Word embeddings (Word2Vec, GloVe)", "Transformers & attention", "OpenCV & image processing", "Object detection basics"]},
               {"module": "Module 6: Deployment & Projects", "topics": ["Model saving & loading", "Flask/FastAPI for model serving", "Docker for ML deployment", "Cloud deployment (AWS/GCP)", "End-to-end AI project"]},
           ]),
    course("Freelancing Course", "office", "fa-solid fa-laptop-code", "2 months", "beginner", "PKR 12,000", "both", "Mr. Jahanzeb Afsar",
           ["Freelancing platforms overview", "Upwork & Fiverr profile setup", "Proposal & gig writing", "Client communication & management", "Pricing & negotiation strategies", "Portfolio building", "Payment & withdrawal methods"],
           ["Basic computer skills", "Any one marketable skill (writing, design, programming, etc.)"],
           cert=C + " — Freelancing",
           proj=["Upwork profile with 3 gigs", "Fiverr gig portfolio", "Client proposal template pack", "Personal portfolio website"],
           content=[
               {"module": "Module 1: Freelancing Fundamentals", "topics": ["What is freelancing & how it works", "Top platforms: Upwork, Fiverr, Freelancer", "Skills that sell online", "Setting realistic income goals"]},
               {"module": "Module 2: Profile Setup", "topics": ["Creating a standout Upwork profile", "Fiverr seller account setup", "Profile photo, bio & portfolio", "Skill tags & SEO for profiles"]},
               {"module": "Module 3: Gigs & Proposals", "topics": ["Writing winning Fiverr gigs", "Crafting Upwork cover letters", "Pricing your services", "Packages & tiers strategy"]},
               {"module": "Module 4: Client Management", "topics": ["Effective client communication", "Setting expectations & deadlines", "Handling revisions & disputes", "Building long-term client relationships"]},
               {"module": "Module 5: Marketing & Branding", "topics": ["Personal brand for freelancers", "LinkedIn for leads", "Social media marketing basics", "Building a portfolio website"]},
               {"module": "Module 6: Payments & Growth", "topics": ["Payment methods (Payoneer, Wise, PayPal)", "Tax & legal basics for freelancers", "Scaling from freelancer to agency", "Time management & productivity"]},
           ]),
    course("Graphics Design Course", "design", "fa-solid fa-palette", "3 months", "beginner", "PKR 15,000", "both", "Ms. Ayesha Batool",
           ["Design fundamentals & theory", "Adobe Photoshop", "Adobe Illustrator", "Adobe InDesign", "Canva & Figma basics", "Logo & brand identity design", "Social media & print design"],
           ["Basic computer knowledge"],
           cert=C + " — Graphics Design",
           proj=["Logo design for a brand", "Social media post pack", "Business card & letterhead", "Poster & flyer design"],
           content=[
               {"module": "Module 1: Design Fundamentals", "topics": ["Elements of design (line, shape, color, texture)", "Principles of design (balance, contrast, alignment)", "Color theory & psychology", "Typography basics"]},
               {"module": "Module 2: Adobe Photoshop", "topics": ["Photoshop interface & tools", "Photo editing & retouching", "Layers, masks & blending modes", "Creating social media graphics"]},
               {"module": "Module 3: Adobe Illustrator", "topics": ["Vector graphics & paths", "Pen tool & shapes", "Logo design in Illustrator", "Icons & illustrations"]},
               {"module": "Module 4: Adobe InDesign", "topics": ["InDesign workspace & setup", "Multi-page documents & brochures", "Text & image layout", "Print-ready file export"]},
               {"module": "Module 5: Brand Identity Design", "topics": ["Logo design process", "Color palettes & brand guidelines", "Business cards & stationery", "Brand style guide creation"]},
                {"module": "Module 6: Modern Tools & Portfolio", "topics": ["Canva for quick designs", "Figma for UI/UX basics", "Building a design portfolio on Behance", "Freelancing as a graphic designer"]},
            ]),
    course("Python Programming Course", "programming", "fa-brands fa-python", "2 months", "beginner", "PKR 12,000", "both", "Ms. Ayesha Batool",
           ["Python basics & syntax", "Data types & variables", "Control flow & loops", "Functions & modules", "File handling & exceptions", "OOP in Python", "Intro to libraries (NumPy, Pandas, Matplotlib)"],
           ["Basic computer knowledge"],
           cert=C + " — Python Programming",
           proj=["Calculator app", "File manager script", "Data analysis with Pandas", "Simple web scraper"],
           content=[
               {"module": "Module 1: Python Basics", "topics": ["Installing Python & IDE setup", "Variables & data types", "Input/output & string formatting", "Comments & best practices"]},
               {"module": "Module 2: Control Flow", "topics": ["Conditional statements (if/elif/else)", "While loops", "For loops & range()", "Break, continue & pass"]},
               {"module": "Module 3: Data Structures", "topics": ["Lists & tuples", "Dictionaries & sets", "List comprehensions", "Nested data structures"]},
               {"module": "Module 4: Functions & Modules", "topics": ["Defining & calling functions", "Arguments & return values", "Lambda functions & decorators", "Creating & importing modules"]},
               {"module": "Module 5: File Handling & OOP", "topics": ["Reading & writing files", "Exception handling (try/except)", "Classes & objects", "Inheritance & polymorphism"]},
                {"module": "Module 6: Libraries & Projects", "topics": ["NumPy for numerical computing", "Pandas for data manipulation", "Matplotlib for visualization", "Building a complete Python project"]},
            ]),
    course("Spoken English / IELTS Course", "languages", "fa-solid fa-microphone-lines", "2 months", "beginner", "PKR 10,000", "both", "Mr. Ashfaq",
           ["English grammar fundamentals", "Vocabulary building", "Speaking & pronunciation", "Listening comprehension", "Reading & writing skills", "IELTS exam preparation", "Confidence & fluency practice"],
           ["Basic English knowledge"],
           cert=C + " — Spoken English / IELTS",
           proj=["Self-introduction speech", "Group discussion practice", "IELTS mock test (all 4 modules)", "Presentation in English"],
           content=[
               {"module": "Module 1: Grammar Fundamentals", "topics": ["Parts of speech", "Tenses (past, present, future)", "Sentence structure & clauses", "Common grammar mistakes"]},
               {"module": "Module 2: Vocabulary & Pronunciation", "topics": ["Building everyday vocabulary", "Synonyms, antonyms & idioms", "Pronunciation & phonetics", "Accent neutralization basics"]},
               {"module": "Module 3: Speaking Skills", "topics": ["Daily conversation practice", "Role-plays & dialogues", "Speaking on familiar topics", "Fluency & confidence building"]},
               {"module": "Module 4: Listening & Reading", "topics": ["Active listening exercises", "Understanding different accents", "Reading comprehension strategies", "Skimming & scanning techniques"]},
               {"module": "Module 5: IELTS Preparation", "topics": ["IELTS test format & scoring", "Writing Task 1 & Task 2", "Speaking test practice (3 parts)", "Time management strategies"]},
               {"module": "Module 6: Mock Tests & Review", "topics": ["Full-length IELTS mock tests", "Individual feedback & improvement plan", "Presentation & public speaking", "Final assessment & certification"]},
           ]),
]

CERTIFICATIONS = [
    dict(name="Huawei HCCDA-AI/TE/SA (100% Free)", provider="Huawei", fee="Free", mode="Online"),
    dict(name="Cisco CCNA/CCNP", provider="Cisco", fee="PKR 35,000–60,000", mode="Online"),
    dict(name="CompTIA A+/Network+/Security+", provider="CompTIA", fee="PKR 32,000–40,000", mode="Online"),
    dict(name="EC-Council CEH/CHFI", provider="EC-Council", fee="PKR 75,000–80,000", mode="Online"),
    dict(name="AWS Certification", provider="Amazon", fee="PKR 12,000–25,000", mode="Online"),
    dict(name="Microsoft AZ-900/PL-300", provider="Microsoft", fee="PKR 15,000–18,000", mode="Online"),
    dict(name="Google Cloud Associate Cloud Engineer", provider="Google", fee="PKR 20,000", mode="Online"),
    dict(name="Oracle OCA Java SE 8", provider="Oracle", fee="PKR 30,000", mode="Online"),
    dict(name="Adobe Certified Associate", provider="Adobe", fee="PKR 15,000", mode="Online"),
    dict(name="CS Technologies Certificate of Completion", provider="In-house", fee="Included in course", mode="On completion"),
]

SCHEDULE = [
    dict(day="Mon", time="16:00–17:00", course="Android App Development", instructor="Mr. Jahanzeb Afsar", room="Lab 2 / Online", batch="evening", program="regular", status="running"),
    dict(day="Mon", time="16:00–17:00", course="Full Stack Web Development", instructor="Mr. Jahanzeb Afsar", room="Lab 1 / Online", batch="evening", program="regular", status="running"),
    dict(day="Tue", time="18:00–19:00", course="Cyber Security Course", instructor="Mr. Huzaifa", room="Lab 3 / Online", batch="evening", program="regular", status="running"),
    dict(day="Wed", time="18:00–19:00", course="AI Professional Course", instructor="Ms. Ayesha Batool", room="Lab 1 / Online", batch="evening", program="regular", status="running"),
    dict(day="Thu", time="17:00–18:00", course="Data Analytics Course", instructor="Engr. Aamir Jamil", room="Lab 2 / Online", batch="evening", program="regular", status="running"),
    dict(day="Tue", time="18:00–19:00", course="Cyber Security (Batch 2)", instructor="Mr. Huzaifa", room="Lab 4 / Online", batch="evening", program="regular", status="running"),
    dict(day="Fri", time="17:00–18:00", course="Freelancing Course", instructor="Mr. Jahanzeb Afsar", room="Lab 2 / Online", batch="evening", program="regular", status="running"),
    dict(day="Sat", time="15:00–16:00", course="Graphics Design Course", instructor="Ms. Ayesha Batool", room="Lab 3 / Online", batch="weekend", program="regular", status="running"),
    dict(day="Wed", time="17:00–18:00", course="Python Programming Course", instructor="Ms. Ayesha Batool", room="Lab 2 / Online", batch="evening", program="regular", status="running"),
    dict(day="Mon", time="15:00–16:00", course="Spoken English / IELTS Course", instructor="Mr. Ashfaq", room="Lab 3 / Online", batch="evening", program="regular", status="upcoming"),
]

INSTRUCTORS = [
    dict(name="Jahanzeb Afsar", role="Android & Full Stack Web Development", certs=["BS CS", "Android Associate", "Kotlin Certified", "MERN Stack"], img="https://placehold.co/300x300/0a1f44/22d3ee?text=JA"),
    dict(name="Aamir Jamil", role="Data Analytics & Engineering", certs=["BS EE", "Data Analyst", "Power BI"], img="https://placehold.co/300x300/0d2a5c/f97316?text=AJ"),
    dict(name="Huzaifa", role="Cyber Security & Ethical Hacking", certs=["CEH", "Security+", "Network+"], img="https://placehold.co/300x300/0a1f44/22d3ee?text=HZ"),
    dict(name="Ayesha Batool", role="AI & Machine Learning", certs=["MS CS", "TensorFlow", "AI Certified"], img="https://placehold.co/300x300/0d2a5c/f97316?text=AB"),
    dict(name="Ashfaq", role="Spoken English & IELTS", certs=["MA English", "IELTS Certified", "TESOL"], img="https://placehold.co/300x300/0a1f44/22d3ee?text=AS"),
]

TESTIMONIALS = [
    dict(quote="The Android App Development course was amazing! I built 4 real apps and now work as a Junior Android Developer at a software house.", author="Ali Hassan", course="Android App Development"),
    dict(quote="Data Analytics course changed my career. I learned Power BI and Python — landed a remote analyst job within 2 months of completing.", author="Fatima Khan", course="Data Analytics Course"),
    dict(quote="Full Stack Web Development at CS Technologies was the best decision. The MERN projects helped me crack a developer interview at a top company.", author="Bilal Ahmed", course="Full Stack Web Development"),
    dict(quote="The Cyber Security course was intense and practical. I'm now working as a SOC Analyst. Mr. Huzaifa's teaching style is outstanding!", author="Hamza Tariq", course="Cyber Security Course"),
    dict(quote="AI Professional Course exceeded my expectations. Ms. Ayesha Batool's deep knowledge of TensorFlow and NLP helped me build real AI projects.", author="Zainab Ali", course="AI Professional Course"),
    dict(quote="Best IT institute in Rawalpindi! Affordable fees, excellent instructors, and real-world projects. Highly recommended.", author="Sana Malik", course="Full Stack Web Development"),
    dict(quote="From zero to Android developer in 3 months. The Kotlin and Firebase modules were spot on. Thank you CS Technologies!", author="Imran Yousaf", course="Android App Development"),
    dict(quote="The AI course gave me the confidence to apply for ML engineer roles. The deep learning projects were industry-relevant.", author="Ayesha Siddiqui", course="AI Professional Course"),
    dict(quote="The Freelancing course was a game-changer. I set up my Upwork profile, landed my first client within a week, and now earn in dollars from home.", author="Usman Ghani", course="Freelancing Course"),
    dict(quote="Graphics Design course taught me Photoshop and Illustrator from scratch. I now design logos and social media content for multiple clients on Fiverr.", author="Maryam Noor", course="Graphics Design Course"),
    dict(quote="Python Programming course was my first step into coding. The hands-on projects and Pandas module prepared me for the Data Analytics course.", author="Daniyal Khan", course="Python Programming Course"),
    dict(quote="The Spoken English / IELTS course transformed my confidence. Mr. Ashfaq's teaching helped me score 7.5 bands in IELTS!", author="Fatima Zahra", course="Spoken English / IELTS Course"),
]

GALLERY = [
    dict(src="https://images.unsplash.com/photo-1461742902813-9deff54a5b42?w=400&h=500&fit=crop&q=80", caption="Programming Lab 1", order=1),
    dict(src="https://images.unsplash.com/photo-1498050108023-5b4c2800c421?w=400&h=300&fit=crop&q=80", caption="Smart Classroom", order=2),
    dict(src="https://images.unsplash.com/photo-1523247526-0f8a0e0c0c0e?w=400&h=450&fit=crop&q=80", caption="AI Workshop", order=3),
    dict(src="https://images.unsplash.com/photo-1523050848167-3580c3f0e0e0?w=400&h=350&fit=crop&q=80", caption="Graduation Ceremony", order=4),
    dict(src="https://images.unsplash.com/photo-1497483929491-e1e1e1e1e1e1?w=400&h=400&fit=crop&q=80", caption="Web Development Lab", order=5),
    dict(src="https://images.unsplash.com/photo-1503640524213-8e9c3e0c0c0e?w=400&h=300&fit=crop&q=80", caption="Tech Seminar", order=6),
    dict(src="https://images.unsplash.com/photo-1556761175-4b46a572b266?w=400&h=500&fit=crop&q=80", caption="Project Demo Day", order=7),
    dict(src="https://images.unsplash.com/photo-1454165754-b9401f370edf?w=400&h=350&fit=crop&q=80", caption="Certification Day", order=8),
    dict(src="https://images.unsplash.com/photo-1558494921-44c3de8f0a5e?w=400&h=400&fit=crop&q=80", caption="Networking Lab", order=9),
    dict(src="https://images.unsplash.com/photo-1626786325473-78c5e0c0c0e0?w=400&h=300&fit=crop&q=80", caption="Design Studio", order=10),
]


class Command(BaseCommand):
    help = "Seed content tables with comprehensive default data."

    def handle(self, *args, **opts):
        Course.objects.all().delete()
        Certification.objects.all().delete()
        ScheduleItem.objects.all().delete()
        Instructor.objects.all().delete()
        Testimonial.objects.all().delete()
        GalleryImage.objects.all().delete()

        Course.objects.bulk_create([Course(**c) for c in COURSES])
        Certification.objects.bulk_create([Certification(**c) for c in CERTIFICATIONS])
        ScheduleItem.objects.bulk_create([ScheduleItem(**s) for s in SCHEDULE])
        Instructor.objects.bulk_create([Instructor(**i) for i in INSTRUCTORS])
        Testimonial.objects.bulk_create([Testimonial(**t) for t in TESTIMONIALS])
        GalleryImage.objects.bulk_create([GalleryImage(**g) for g in GALLERY])

        self.stdout.write(self.style.SUCCESS(
            f"Seeded: {len(COURSES)} courses, {len(CERTIFICATIONS)} certs, "
            f"{len(SCHEDULE)} schedule items, {len(INSTRUCTORS)} instructors, "
            f"{len(TESTIMONIALS)} testimonials, {len(GALLERY)} gallery images."
        ))