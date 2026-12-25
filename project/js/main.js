/* ============================================================
   CS Technologies Rawalpindi — main.js
   EDIT POINTS (search these comments):
     // EDIT: courses        — course catalog
     // EDIT: certifications — cert voucher fees
     // EDIT: schedule       — weekly timetable
     // EDIT: instructors    — team members
     // EDIT: testimonials   — student reviews
     // EDIT: gallery        — campus photos
   ============================================================ */

/* ---------- EDIT: courses ---------- */
const courses = [
  { id:1, cat:"programming", icon:"fa-solid fa-mobile-screen-button", title:"Android App Development", duration:"3 months", level:"Intermediate", fee:"PKR 20,000", mode:"Onsite/Online", instructor:"Mr. Jahanzeb Afsar",
    syllabus:["Android Studio & Kotlin", "UI design & XML layouts", "Activities & fragments", "RecyclerView & adapters", "API integration (Retrofit)", "Firebase & push notifications", "Google Play deployment"],
    requirements:["Basic programming knowledge"],
    certification:"CS Technologies Certificate of Completion \u2014 Android App Development",
    projects:["E-commerce app", "Weather app", "Chat app with Firebase", "News reader app"] },
  { id:2, cat:"programming", icon:"fa-solid fa-chart-line", title:"Data Analytics Course", duration:"3 months", level:"Intermediate", fee:"PKR 18,000", mode:"Onsite/Online", instructor:"Engr. Aamir Jamil",
    syllabus:["Excel for analytics", "Python (Pandas, NumPy)", "Data visualization (Matplotlib, Seaborn)", "Power BI & dashboards", "SQL for data analysis", "Statistical analysis", "Real-world data projects"],
    requirements:["Basic computer knowledge"],
    certification:"CS Technologies Certificate of Completion \u2014 Data Analytics",
    projects:["Sales dashboard", "Customer segmentation analysis", "Financial data report", "Power BI dashboard"] },
  { id:3, cat:"web", icon:"fa-solid fa-code", title:"Full Stack Web Development", duration:"6 months", level:"Mixed", fee:"PKR 25,000", mode:"Onsite/Online", instructor:"Mr. Jahanzeb Afsar",
    syllabus:["HTML5 & CSS3", "JavaScript ES6+", "Tailwind & Bootstrap", "React.js", "Node.js & Express", "MongoDB & SQL", "JWT auth & deployment"],
    requirements:["Basic computer skills"],
    certification:"CS Technologies Certificate of Completion \u2014 Full Stack Web Development",
    projects:["E-commerce platform", "Social media app", "Blog with CMS", "Real-time chat app"] },
  { id:4, cat:"security", icon:"fa-solid fa-shield-halved", title:"Cyber Security Course", duration:"4 months", level:"Intermediate", fee:"PKR 22,000", mode:"Onsite/Online", instructor:"Mr. Huzaifa",
    syllabus:["Security fundamentals", "Network security & firewalls", "Threats & vulnerabilities", "Security tools (Nmap, Wireshark, Metasploit)", "Cryptography & encryption", "Incident response", "Ethical hacking basics"],
    requirements:["Basic IT & networking knowledge"],
    certification:"CS Technologies Certificate of Completion \u2014 Cyber Security",
    projects:["Network vulnerability scan", "Wireshark traffic analysis", "Penetration test report", "Security audit checklist"] },
  { id:5, cat:"programming", icon:"fa-solid fa-brain", title:"AI Professional Course", duration:"6 months", level:"Advanced", fee:"PKR 35,000", mode:"Onsite/Online", instructor:"Ms. Ayesha Batool",
    syllabus:["Python for AI", "Math & statistics for ML", "Machine learning (Scikit-learn)", "Deep learning (TensorFlow/Keras)", "NLP & computer vision", "AI model deployment", "Real-world AI projects"],
    requirements:["Python basics", "Math/statistics fundamentals"],
    certification:"CS Technologies Certificate of Completion \u2014 AI Professional",
    projects:["Image classifier", "NLP chatbot", "Recommendation system", "AI-powered web app"] },
];

/* ---------- EDIT: certifications ---------- */
const certifications = [
  { name:'Huawei HCCDA-AI/TE/SA (100% Free)', provider:'Huawei', fee:'Free', mode:'Online' },
  { name:'Cisco CCNA/CCNP', provider:'Cisco', fee:'PKR 35,000–60,000', mode:'Online' },
  { name:'CompTIA A+/Network+/Security+', provider:'CompTIA', fee:'PKR 32,000–40,000', mode:'Online' },
  { name:'EC-Council CEH/CHFI', provider:'EC-Council', fee:'PKR 75,000–80,000', mode:'Online' },
  { name:'AWS Certification', provider:'Amazon', fee:'PKR 12,000–25,000', mode:'Online' },
  { name:'Microsoft AZ-900/PL-300', provider:'Microsoft', fee:'PKR 15,000–18,000', mode:'Online' },
  { name:'Google Cloud Associate Cloud Engineer', provider:'Google', fee:'PKR 20,000', mode:'Online' },
  { name:'Oracle OCA Java SE 8', provider:'Oracle', fee:'PKR 30,000', mode:'Online' },
  { name:'Adobe Certified Associate', provider:'Adobe', fee:'PKR 15,000', mode:'Online' },
  { name:'CS Technologies Certificate of Completion', provider:'In-house', fee:'Included in course', mode:'On completion' },
];

/* ---------- EDIT: schedule ---------- */
const schedule = [

  { day:'Mon', time:'16:00–17:00', course:'Android App Development', instructor:'Mr. Jahanzeb Afsar', room:'Lab 2 / Online', batch:'evening', program:'regular', status:'running' },
  { day:'Mon', time:'16:00–17:00', course:'Full Stack Web Development', instructor:'Mr. Jahanzeb Afsar', room:'Lab 1 / Online', batch:'evening', program:'regular', status:'running' },
  { day:'Tue', time:'18:00–19:00', course:'Cyber Security Course', instructor:'Mr. Huzaifa', room:'Lab 3 / Online', batch:'evening', program:'regular', status:'running' },
  { day:'Wed', time:'18:00–19:00', course:'AI Professional Course', instructor:'Ms. Ayesha Batool', room:'Lab 1 / Online', batch:'evening', program:'regular', status:'running' },
  { day:'Thu', time:'17:00–18:00', course:'Data Analytics Course', instructor:'Engr. Aamir Jamil', room:'Lab 2 / Online', batch:'evening', program:'regular', status:'running' },
  { day:'Tue', time:'18:00–19:00', course:'Cyber Security (Batch 2)', instructor:'Mr. Huzaifa', room:'Lab 4 / Online', batch:'evening', program:'regular', status:'running' },
];


/* ---------- EDIT: instructors ---------- */
const instructors = [
  { name:'Jahanzeb Afsar', role:'Android & Full Stack Web Dev', certs:['BS CS','Android Associate','Kotlin Certified','MERN Stack'], img:'https://placehold.co/300x300/0a1f44/22d3ee?text=JA' },
  { name:'Aamir Jamil', role:'Data Analytics & Engineering', certs:['BS EE','Data Analyst','Power BI'], img:'https://placehold.co/300x300/0d2a5c/f97316?text=AJ' },
  { name:'Huzaifa', role:'Cyber Security & Ethical Hacking', certs:['CEH','Security+','Network+'], img:'https://placehold.co/300x300/0a1f44/22d3ee?text=HZ' },
  { name:'Ayesha Batool', role:'AI & Machine Learning', certs:['MS CS','TensorFlow','AI Certified'], img:'https://placehold.co/300x300/0d2a5c/f97316?text=AB' },
];

/* ---------- EDIT: testimonials ---------- */
const testimonials = [
  { quote:"The Android App Development course was amazing! I built 4 real apps and now work as a Junior Android Developer at a software house.", author:'Ali Hassan', course:'Android App Development' },
  { quote:"Data Analytics course changed my career. I learned Power BI and Python — landed a remote analyst job within 2 months of completing.", author:'Fatima Khan', course:'Data Analytics Course' },
  { quote:"Full Stack Web Development at CS Technologies was the best decision. The MERN projects helped me crack a developer interview at a top company.", author:'Bilal Ahmed', course:'Full Stack Web Development' },
  { quote:"The Cyber Security course was intense and practical. I'm now working as a SOC Analyst. Mr. Huzaifa's teaching style is outstanding!", author:'Hamza Tariq', course:'Cyber Security Course' },
  { quote:"AI Professional Course exceeded my expectations. Ms. Ayesha Batool's deep knowledge of TensorFlow and NLP helped me build real AI projects.", author:'Zainab Ali', course:'AI Professional Course' },
  { quote:"Best IT institute in Rawalpindi! Affordable fees, excellent instructors, and real-world projects. Highly recommended.", author:'Sana Malik', course:'Full Stack Web Development' },
  { quote:"From zero to Android developer in 3 months. The Kotlin and Firebase modules were spot on. Thank you CS Technologies!", author:'Imran Yousaf', course:'Android App Development' },
  { quote:"The AI course gave me the confidence to apply for ML engineer roles. The deep learning projects were industry-relevant.", author:'Ayesha Siddiqui', course:'AI Professional Course' },
];


/* ============================================================
   API INTEGRATION
   Change API_BASE if your backend runs elsewhere.
   The site falls back to the hardcoded arrays above when the
   API is unreachable, so it always works standalone.
   ============================================================ */
const API_BASE = 'http://127.0.0.1:8000/api';

async function apiFetch(path) {
  try {
    const res = await fetch(API_BASE + path, { headers: { 'Accept': 'application/json' } });
    if (!res.ok) return null;
    return await res.json();
  } catch (e) {
    return null; // offline / backend down → use local data
  }
}

async function apiPost(path, payload) {
  try {
    const res = await fetch(API_BASE + path, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(payload),
    });
    return { ok: res.ok, data: await res.json().catch(() => ({})) };
  } catch (e) {
    return { ok: false, data: { error: 'Network error' } };
  }
}

// Map API course shape → local shape used by render functions
function mapCourse(c) {
  return {
    id: c.id, cat: c.category, icon: c.icon, title: c.title,
    duration: c.duration, level: c.level, fee: c.fee,
    mode: c.mode === 'both' ? 'Onsite/Online' : (c.mode === 'onsite' ? 'Onsite' : 'Online'),
    instructor: c.instructor, syllabus: c.syllabus || [], requirements: c.requirements || [],
    certification: c.certification || 'CS Technologies Certificate of Completion',
    projects: c.projects || [], content: c.content || [],
  };
}

/* ============================================================
   INIT
   ============================================================ */
document.addEventListener('DOMContentLoaded', async () => {
  // Preloader — hide as soon as everything is ready
  const hidePreloader = () => {
    const pl = document.getElementById('preloader');
    if (pl) { pl.classList.add('gone'); setTimeout(() => { pl.style.display = 'none'; }, 600); }
  };
  window.addEventListener('load', hidePreloader);

  // AOS (guarded in case CDN fails)
  try { if (window.AOS) AOS.init({ duration: 700, once: true, offset: 80, disable: window.matchMedia('(prefers-reduced-motion: reduce)').matches }); } catch (e) { console.warn('AOS init failed:', e); }

  // Year
  try { document.getElementById('year').textContent = new Date().getFullYear(); } catch (e) {}

  // Typed.js (guarded)
  try {
    if (window.Typed && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      new Typed('#typed-courses', {
        strings: ['Python', 'Web Development', 'Cybersecurity', 'Networking', 'Graphic Design', 'Huawei HCIA', 'and 30+ more…'],
        typeSpeed: 80, backSpeed: 40, backDelay: 1500, loop: true, smartBackspace: true
      });
    } else {
      document.getElementById('typed-courses').textContent = '30+ in-demand courses';
    }
  } catch (e) { console.warn('Typed init failed:', e); }

  // Core UI features (all independent of API)
  try { initTheme(); } catch (e) { console.warn(e); }
  try { initNavbar(); } catch (e) { console.warn(e); }

  try { initScrollProgress(); } catch (e) { console.warn(e); }

  try { initChatbot(); } catch (e) { console.warn('Chatbot init failed:', e); }

  // Load content from backend; fall back to local arrays if API unavailable.
  let courseData = courses, certData = certifications, scheduleData = schedule,
      instructorData = instructors, testimonialData = testimonials;
  try {
    const [apiCourses, apiCerts, apiSchedule, apiInstructors, apiTestimonials] = await Promise.all([
      apiFetch('/courses/'),
      apiFetch('/certifications/'),
      apiFetch('/schedule/'),
      apiFetch('/instructors/'),
      apiFetch('/testimonials/'),
    ]);
    if (apiCourses && apiCourses.length)      courseData      = apiCourses.map(mapCourse);
    if (apiCerts && apiCerts.length)          certData        = apiCerts;
    if (apiSchedule && apiSchedule.length)    scheduleData    = apiSchedule;
    if (apiInstructors && apiInstructors.length) instructorData  = apiInstructors;
    if (apiTestimonials && apiTestimonials.length) testimonialData = apiTestimonials;
  } catch (e) { console.warn('API load failed, using local data:', e); }

  // Normalize: ensure every course has certification + projects fields
  courseData = courseData.map(c => ({
    ...c,
    certification: c.certification || 'CS Technologies Certificate of Completion',
    projects: c.projects || [],
  }));

  try { renderCourses(courseData); } catch (e) { console.warn(e); }
  try { renderCertifications(certData); } catch (e) { console.warn(e); }
  try { renderSchedule(scheduleData); } catch (e) { console.warn(e); }
  try { renderScheduleCourses(courseData); } catch (e) { console.warn(e); }
  try { renderInstructors(instructorData); } catch (e) { console.warn(e); }
  try { renderTestimonials(testimonialData); } catch (e) { console.warn(e); }

  try { initSearch(courseData, certData, scheduleData, instructorData); } catch (e) { console.warn(e); }

  try { initForm(courseData); } catch (e) { console.warn(e); }
  try { initNewsletter(); } catch (e) { console.warn(e); }
  try { initAnimations(); } catch (e) { console.warn(e); }
  try { initApplicationForm(); } catch (e) { console.warn(e); }
  try { initTrackStatus(); } catch (e) { console.warn(e); }
});

/* ---------- Animations ---------- */
function initAnimations() {
  // Section heading underline reveal
  const heads = document.querySelectorAll('.section-head');
  const headObs = new IntersectionObserver((entries) => {
    entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in-view'); headObs.unobserve(en.target); } });
  }, { threshold: 0.3 });
  heads.forEach(h => headObs.observe(h));

  // Generic reveal-up elements
  const reveals = document.querySelectorAll('.reveal-up');
  const revObs = new IntersectionObserver((entries) => {
    entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in-view'); revObs.unobserve(en.target); } });
  }, { threshold: 0.15 });
  reveals.forEach(r => revObs.observe(r));

  // 3D tilt on tilt-card elements
  document.querySelectorAll('.tilt-card').forEach(card => {
    card.addEventListener('mousemove', e => {
      const rect = card.getBoundingClientRect();
      const x = (e.clientX - rect.left) / rect.width - 0.5;
      const y = (e.clientY - rect.top) / rect.height - 0.5;
      card.style.transform = `perspective(800px) rotateX(${-y * 8}deg) rotateY(${x * 8}deg) translateY(-4px)`;
    });
    card.addEventListener('mouseleave', () => { card.style.transform = ''; });
  });

  // Ripple effect on .ripple elements
  document.querySelectorAll('.ripple, .btn-primary, .btn-ghost').forEach(btn => {
    btn.addEventListener('click', e => {
      const wave = document.createElement('span');
      wave.className = 'ripple-wave';
      const rect = btn.getBoundingClientRect();
      const size = Math.max(rect.width, rect.height);
      wave.style.width = wave.style.height = size + 'px';
      wave.style.left = (e.clientX - rect.left - size / 2) + 'px';
      wave.style.top = (e.clientY - rect.top - size / 2) + 'px';
      btn.appendChild(wave);
      setTimeout(() => wave.remove(), 600);
    });
  });

  // Counter animation — animate from 0 to data-target when visible
  const counters = document.querySelectorAll('.counter');
  const counterObs = new IntersectionObserver((entries) => {
    entries.forEach(en => {
      if (!en.isIntersecting) return;
      const el = en.target;
      const target = parseInt(el.dataset.target, 10) || 0;
      if (el.dataset.done) return;
      el.dataset.done = '1';
      const dur = 1800;
      const start = performance.now();
      function tick(now) {
        const p = Math.min((now - start) / dur, 1);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.floor(eased * target).toLocaleString();
        if (p < 1) requestAnimationFrame(tick);
        else el.textContent = target.toLocaleString();
      }
      requestAnimationFrame(tick);
      counterObs.unobserve(el);
    });
  }, { threshold: 0.4 });
  counters.forEach(c => counterObs.observe(c));
}


/* ---------- Theme ---------- */
function initTheme() {
  const root = document.documentElement;
  const stored = localStorage.getItem('theme') || 'dark';
  if (stored === 'dark') root.classList.add('dark');
  else root.classList.remove('dark');
  const toggle = document.getElementById('theme-toggle');
  if (toggle) {
    toggle.addEventListener('click', () => {
      const isDark = root.classList.toggle('dark');
      localStorage.setItem('theme', isDark ? 'dark' : 'light');
    });
  }
}

/* ---------- Navbar ---------- */
function initNavbar() {
  const nav = document.getElementById('navbar');
  const menuBtn = document.getElementById('menu-toggle');
  const mobileMenu = document.getElementById('mobile-menu');
  const links = document.querySelectorAll('.nav-link, .mobile-link');
  const sections = [...links].map(l => {
    const href = l.getAttribute('href');
    if (href && href.startsWith('#') && href.length > 1) {
      try { return document.querySelector(href); } catch (e) { return null; }
    }
    return null;
  }).filter(Boolean);

  window.addEventListener('scroll', () => {

    nav.classList.toggle('scrolled', window.scrollY > 40);
    // active link
    let cur = sections[0];
    sections.forEach(s => { if (s && s.offsetTop - 120 <= window.scrollY) cur = s; });
    links.forEach(l => l.classList.toggle('active', l.getAttribute('href') === '#' + (cur?.id || '')));
  });

  if (menuBtn && mobileMenu) {
    menuBtn.addEventListener('click', () => {
      const open = mobileMenu.classList.toggle('hidden') === false;
      menuBtn.setAttribute('aria-expanded', open);
    });
    document.querySelectorAll('.mobile-link').forEach(l => l.addEventListener('click', () => mobileMenu.classList.add('hidden')));
  }
}

/* ---------- Search bar ---------- */
function initSearch(courseData, certData, scheduleData, instructorData) {
  const searchData = [
    ...courseData.map(c => ({ type: 'Course', title: c.title, icon: c.icon, desc: c.duration + ' · ' + c.level, link: 'courses.html' })),
    ...certData.map(c => ({ type: 'Cert', title: c.name, icon: 'fa-solid fa-certificate', desc: c.provider + ' · ' + c.fee, link: 'certifications.html' })),
    ...scheduleData.map(s => ({ type: 'Schedule', title: s.course, icon: 'fa-solid fa-clock', desc: s.day + ' ' + s.time + ' · ' + s.instructor, link: 'schedule.html' })),
    ...instructorData.map(i => ({ type: 'Instructor', title: i.name, icon: 'fa-solid fa-user-tie', desc: i.role, link: 'instructors.html' })),
  ];

  function attachSearch(inputId, resultsId) {
    const input = document.getElementById(inputId);
    const results = document.getElementById(resultsId);
    if (!input || !results) return;

    input.addEventListener('input', () => {
      const q = input.value.trim().toLowerCase();
      if (!q) { results.classList.add('hidden'); return; }
      const matches = searchData.filter(d => d.title.toLowerCase().includes(q) || d.desc.toLowerCase().includes(q)).slice(0, 8);
      if (!matches.length) { results.innerHTML = '<p class="px-4 py-3 text-sm text-slate-400">No results found</p>'; results.classList.remove('hidden'); return; }
      results.innerHTML = matches.map(m => `<a href="${m.link}" class="search-item flex items-center gap-3 px-4 py-2.5 hover:bg-brand-cyan/10 border-b border-white/5 last:border-0 transition"><i class="${m.icon} text-brand-cyan w-5"></i><div class="flex-1 min-w-0"><p class="text-sm font-medium text-white truncate">${m.title}</p><p class="text-xs text-slate-400 truncate">${m.desc}</p></div><span class="text-[10px] text-brand-cyan uppercase tracking-wider">${m.type}</span></a>`).join('');
      results.classList.remove('hidden');
    });

    input.addEventListener('focus', () => { if (input.value.trim()) results.classList.remove('hidden'); });
    document.addEventListener('click', e => { if (!e.target.closest('#' + inputId) && !e.target.closest('#' + resultsId)) results.classList.add('hidden'); });
    results.addEventListener('click', e => { if (e.target.closest('.search-item')) { results.classList.add('hidden'); input.value = ''; } });
  }

  attachSearch('nav-search', 'search-results');
  attachSearch('nav-search-mobile', 'search-results-mobile');
}

/* ---------- Scroll progress + back to top ---------- */
function initScrollProgress() {
  const bar = document.getElementById('scroll-progress');
  window.addEventListener('scroll', () => {
    const h = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = (window.scrollY / h * 100) + '%';
  });
}


/* ---------- Courses ---------- */
function renderCourses(courseData) {
  const grid = document.getElementById('course-grid');
  const modal = document.getElementById('course-modal');
  const modalContent = document.getElementById('modal-content');
  const modalClose = document.getElementById('modal-close');

  function paint(filter) {
    grid.innerHTML = '';
    courseData.filter(c => filter === 'all' || c.cat === filter).forEach((c, i) => {
      const card = document.createElement('div');
      card.className = 'course-card tilt-card';
      card.setAttribute('data-aos', 'fade-up');
      card.setAttribute('data-aos-delay', (i % 3) * 100);
      card.innerHTML = `
        <div class="course-card-inner">
          <div class="card-body glass rounded-2xl p-5 h-full flex flex-col">
            <div class="flex items-center justify-between mb-3">
              <i class="${c.icon} text-3xl text-brand-cyan"></i>
              <span class="badge badge-open">${c.mode}</span>
            </div>
            <h3 class="font-heading font-bold text-lg mb-1">${c.title}</h3>
            <p class="text-xs text-slate-400 mb-2">${c.level}</p>
            <p class="text-xs text-brand-gold mb-3"><i class="fa-solid fa-certificate mr-1"></i>${c.certification || 'Certificate of Completion'}</p>
            <div class="grid grid-cols-2 gap-2 text-xs mb-4 mt-auto">
              <div><i class="fa-solid fa-clock text-brand-cyan"></i> ${c.duration}</div>
              <div><i class="fa-solid fa-tag text-brand-cyan"></i> ${c.fee}</div>
            </div>
            <button class="btn-ghost text-sm justify-center view-details" data-id="${c.id}">View Details</button>
          </div>
        </div>`;
      grid.appendChild(card);
    });
    AOS.refresh();
    grid.querySelectorAll('.view-details').forEach(b => b.addEventListener('click', e => openModal(+e.currentTarget.dataset.id)));
  }

  function openModal(id) {
    const c = courseData.find(x => x.id === id);
    const catLabel = ({programming:'Programming',web:'Web Development',networking:'Networking',security:'Cybersecurity',design:'Graphics/Design',office:'Office/Freelancing'})[c.cat] || c.cat;
    modalContent.innerHTML = `
      <div class="text-center mb-5">
        <div class="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-brand-cyan/10 mb-3">
          <i class="${c.icon} text-3xl text-brand-cyan"></i>
        </div>
        <h3 class="font-heading text-2xl font-bold mb-1">${c.title}</h3>
        <span class="badge badge-open">${catLabel}</span>
      </div>

      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-5">
        <div class="glass rounded-xl p-3 text-center">
          <i class="fa-solid fa-signal text-brand-cyan mb-1"></i>
          <p class="text-xs text-slate-400">Level</p>
          <p class="text-sm font-semibold">${c.level}</p>
        </div>
        <div class="glass rounded-xl p-3 text-center">
          <i class="fa-solid fa-clock text-brand-cyan mb-1"></i>
          <p class="text-xs text-slate-400">Duration</p>
          <p class="text-sm font-semibold">${c.duration}</p>
        </div>
        <div class="glass rounded-xl p-3 text-center">
          <i class="fa-solid fa-laptop text-brand-cyan mb-1"></i>
          <p class="text-xs text-slate-400">Mode</p>
          <p class="text-sm font-semibold">${c.mode}</p>
        </div>
        <div class="glass rounded-xl p-3 text-center">
          <i class="fa-solid fa-tag text-brand-gold mb-1"></i>
          <p class="text-xs text-slate-400">Fee</p>
          <p class="text-sm font-semibold text-brand-gold">${c.fee}</p>
        </div>
      </div>

      <div class="glass rounded-xl p-3 mb-4 flex items-center gap-3">
        <i class="fa-solid fa-user-tie text-brand-cyan text-lg"></i>
        <div>
          <p class="text-xs text-slate-400">Instructor</p>
          <p class="text-sm font-semibold">${c.instructor}</p>
        </div>
      </div>

      <div class="glass rounded-xl p-3 mb-4 border border-brand-gold/30 flex items-center gap-3">
        <i class="fa-solid fa-certificate text-brand-gold text-lg"></i>
        <div>
          <p class="text-xs text-brand-gold font-semibold">Certification</p>
          <p class="text-sm">${c.certification || 'CS Technologies Certificate of Completion'}</p>
        </div>
      </div>

      <h4 class="font-heading font-semibold mb-2 text-brand-cyan flex items-center gap-2"><i class="fa-solid fa-list-check"></i> Syllabus</h4>
      <ol class="space-y-2 text-sm mb-5 ml-2">
        ${c.syllabus.map((s,i) => `<li class="flex items-start gap-2"><span class="flex-shrink-0 w-5 h-5 rounded-full bg-brand-cyan/20 text-brand-cyan text-xs flex items-center justify-center font-bold">${i+1}</span><span>${s}</span></li>`).join('')}
      </ol>

      ${c.content && c.content.length ? `
      <h4 class="font-heading font-semibold mb-3 text-brand-cyan flex items-center gap-2"><i class="fa-solid fa-book-open-reader"></i> Course Content</h4>
      <div class="space-y-3 mb-5">
        ${c.content.map(mod => `
          <div class="glass rounded-xl p-4">
            <p class="font-semibold text-sm text-brand-cyan mb-2 flex items-center gap-2"><i class="fa-solid fa-layer-group"></i> ${mod.module}</p>
            <ul class="space-y-1 text-sm ml-2">
              ${mod.topics.map(t => `<li class="flex items-start gap-2"><i class="fa-solid fa-angle-right text-brand-accent mt-1 text-xs"></i><span>${t}</span></li>`).join('')}
            </ul>
          </div>
        `).join('')}
      </div>
      ` : ''}

      ${c.projects && c.projects.length ? `
      <h4 class="font-heading font-semibold mb-2 text-brand-cyan flex items-center gap-2"><i class="fa-solid fa-folder-open"></i> Projects</h4>
      <ul class="space-y-1 text-sm mb-5 ml-2">${c.projects.map(p => `<li class="flex items-start gap-2"><i class="fa-solid fa-code text-brand-accent mt-1"></i><span>${p}</span></li>`).join('')}</ul>
      ` : ''}

      <h4 class="font-heading font-semibold mb-2 text-brand-cyan flex items-center gap-2"><i class="fa-solid fa-clipboard-check"></i> Requirements</h4>
      <ul class="space-y-1 text-sm mb-5 ml-2">${c.requirements.map(r => `<li class="flex items-start gap-2"><i class="fa-solid fa-circle-check text-brand-accent mt-1"></i><span>${r}</span></li>`).join('')}</ul>

      <a href="enroll.html" class="btn-primary w-full justify-center text-center close-modal"><i class="fa-solid fa-graduation-cap mr-2"></i>Enroll in this course</a>`;
    modal.classList.remove('hidden'); modal.classList.add('flex');
    modalContent.querySelector('.close-modal')?.addEventListener('click', () => closeModal());
  }
  function closeModal() { modal.classList.add('hidden'); modal.classList.remove('flex'); }
  modalClose.addEventListener('click', closeModal);
  modal.addEventListener('click', e => { if (e.target === modal) closeModal(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });

  document.querySelectorAll('#course-filters .filter-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('#course-filters .filter-tab').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      paint(tab.dataset.filter);
    });
  });
  paint('all');

  // Populate course select in form + schedule filter
  const formSel = document.getElementById('f-course');
  const schedSel = document.getElementById('filter-course-schedule');
  courseData.forEach(c => {
    formSel.insertAdjacentHTML('beforeend', `<option value="${c.title}">${c.title}</option>`);
    schedSel.insertAdjacentHTML('beforeend', `<option value="${c.title}">${c.title}</option>`);
  });
}

/* ---------- Certifications ---------- */
function renderCertifications(certData) {
  const body = document.getElementById('cert-table-body');
  body.innerHTML = certData.map(c => `
    <tr class="hover:bg-white/5">
      <td class="p-3 font-medium">${c.name}</td>
      <td class="p-3">${c.provider}</td>
      <td class="p-3 text-brand-accent font-semibold">${c.fee}</td>
      <td class="p-3">${c.mode}</td>
    </tr>`).join('');
}

/* ---------- Schedule ---------- */
function renderSchedule(scheduleData) {
  const body = document.getElementById('schedule-body');
  const fBatch = document.getElementById('filter-batch');
  const fProg = document.getElementById('filter-program');
  const fCourse = document.getElementById('filter-course-schedule');

  function paint() {
    const rows = scheduleData.filter(r =>
      (fBatch.value === 'all' || r.batch === fBatch.value) &&
      (fProg.value === 'all' || r.program === fProg.value) &&
      (fCourse.value === 'all' || r.course === fCourse.value)
    );
    body.innerHTML = rows.length ? rows.map(r => `
      <tr class="hover:bg-white/5">
        <td class="p-3 font-semibold">${r.day}</td>
        <td class="p-3">${r.time}</td>
        <td class="p-3">${r.course}</td>
        <td class="p-3">${r.instructor}</td>
        <td class="p-3">${r.room}</td>
        <td class="p-3 capitalize">${r.batch}</td>
        <td class="p-3"><span class="badge badge-${r.status}">${r.status}</span></td>
      </tr>`).join('') : `<tr><td colspan="7" class="p-6 text-center text-slate-400">No classes match your filters.</td></tr>`;
  }
  [fBatch, fProg, fCourse].forEach(s => s.addEventListener('change', paint));
  paint();
}

/* ---------- Schedule Page: All Courses ---------- */
function renderScheduleCourses(courseData) {
  const grid = document.getElementById('all-courses-grid');
  if (!grid) return;
  grid.innerHTML = courseData.map((c, i) => `
    <div class="course-card tilt-card" data-aos="fade-up" data-aos-delay="${(i % 3) * 100}">
      <div class="course-card-inner">
        <div class="card-body glass rounded-2xl p-5 h-full flex flex-col">
          <div class="flex items-center justify-between mb-3">
            <i class="${c.icon} text-3xl text-brand-cyan"></i>
            <span class="badge badge-open">${c.mode}</span>
          </div>
          <h3 class="font-heading font-bold text-lg mb-1">${c.title}</h3>
          <p class="text-xs text-slate-400 mb-2">${c.level}</p>
          <p class="text-xs text-brand-gold mb-3"><i class="fa-solid fa-certificate mr-1"></i>${c.certification || 'Certificate of Completion'}</p>
          <div class="grid grid-cols-2 gap-2 text-xs mb-4 mt-auto">
            <div><i class="fa-solid fa-clock text-brand-cyan"></i> ${c.duration}</div>
            <div><i class="fa-solid fa-tag text-brand-cyan"></i> ${c.fee}</div>
            <div class="col-span-2"><i class="fa-solid fa-user-tie text-brand-cyan"></i> ${c.instructor || 'TBA'}</div>
          </div>
          <a href="enroll.html" class="btn-ghost text-sm justify-center">Enroll Now</a>
        </div>
      </div>
    </div>`).join('');
  if (typeof AOS !== 'undefined') AOS.refresh();
}

/* ---------- Instructors ---------- */
function renderInstructors(instructorData) {
  const grid = document.getElementById('instructor-grid');
  const roleIcons = [
    { kw: 'programming', icon: 'fa-solid fa-code' },
    { kw: 'data', icon: 'fa-solid fa-chart-line' },
    { kw: 'web', icon: 'fa-solid fa-laptop-code' },
    { kw: 'devops', icon: 'fa-brands fa-docker' },
    { kw: 'network', icon: 'fa-solid fa-network-wired' },
    { kw: 'cloud', icon: 'fa-brands fa-aws' },
    { kw: 'security', icon: 'fa-solid fa-shield-halved' },
    { kw: 'cyber', icon: 'fa-solid fa-shield-halved' },
    { kw: 'graphic', icon: 'fa-solid fa-pen-nib' },
    { kw: 'design', icon: 'fa-solid fa-palette' },
    { kw: 'office', icon: 'fa-solid fa-file-excel' },
    { kw: 'wp', icon: 'fa-brands fa-wordpress' },
    { kw: 'java', icon: 'fa-brands fa-java' },
    { kw: 'android', icon: 'fa-brands fa-android' },
    { kw: 'c/c', icon: 'fa-solid fa-code' },
  ];
  function getIcon(role) {
    const r = role.toLowerCase();
    for (const { kw, icon } of roleIcons) { if (r.includes(kw)) return icon; }
    return 'fa-solid fa-user-graduate';
  }
  grid.innerHTML = instructorData.map((p, i) => `
    <div class="instructor-card glass" data-aos="fade-up" data-aos-delay="${(i%4)*100}">
      <div class="instructor-icon-wrap w-full h-24 rounded-t-xl flex items-center justify-center" style="background:linear-gradient(135deg,var(--brand-navy),#0d2a5c);">
        <i class="${getIcon(p.role)} text-base text-brand-cyan" style="filter:drop-shadow(0 0 8px rgba(34,211,238,.3));"></i>
      </div>
      <div class="p-4">
        <h3 class="font-heading font-bold">${p.name}</h3>
        <p class="text-sm text-brand-cyan">${p.role}</p>
        <p class="text-xs text-slate-400 mt-1">${p.certs.join(' · ')}</p>
      </div>
      <div class="socials">
        <a href="#" aria-label="LinkedIn"><i class="fa-brands fa-linkedin-in"></i></a>
        <a href="#" aria-label="Twitter"><i class="fa-brands fa-x-twitter"></i></a>
        <a href="#" aria-label="Email"><i class="fa-solid fa-envelope"></i></a>
      </div>
    </div>`).join('');
}

/* ---------- Testimonials ---------- */
function renderTestimonials(testimonialData) {
  const track = document.getElementById('testimonial-track');
  const dots = document.getElementById('ts-dots');
  let idx = 0, timer;

  function slide() {
    track.innerHTML = `
      <div class="ts-slide glass">
        <i class="fa-solid fa-quote-left text-2xl text-brand-cyan mb-3"></i>
        <p class="quote">"${testimonialData[idx].quote}"</p>
        <p class="author">${testimonialData[idx].author}</p>
        <p class="text-xs text-slate-400">${testimonialData[idx].course}</p>
      </div>`;
    [...dots.children].forEach((d, i) => d.classList.toggle('active', i === idx));
  }
  function next() { idx = (idx + 1) % testimonialData.length; slide(); reset(); }
  function prev() { idx = idx === 0 ? testimonialData.length - 1 : idx - 1; slide(); reset(); }
  function reset() { clearInterval(timer); if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(next, 5000); }

  dots.innerHTML = testimonialData.map((_, i) => `<button class="ts-dot ${i===0?'active':''}" aria-label="Slide ${i+1}"></button>`).join('');
  [...dots.children].forEach((d, i) => d.addEventListener('click', () => { idx = i; slide(); reset(); }));
  document.getElementById('ts-next').addEventListener('click', next);
  document.getElementById('ts-prev').addEventListener('click', prev);
  slide(); reset();
}


/* ---------- Form validation ---------- */
function initForm() {
  const form = document.getElementById('admission-form');
  const success = document.getElementById('form-success');

  function err(id, msg) {
    const input = document.getElementById(id);
    const e = document.querySelector(`.form-error[data-for="${id}"]`);
    e.textContent = msg || '';
    input.classList.toggle('invalid', !!msg);
    return !msg;
  }

  form.addEventListener('submit', async e => {
    e.preventDefault();
    const name = document.getElementById('f-name').value.trim();
    const phone = document.getElementById('f-phone').value.trim();
    const email = document.getElementById('f-email').value.trim();
    const course = document.getElementById('f-course').value;
    const program = document.getElementById('f-program').value;
    const message = document.getElementById('f-message').value.trim();

    let ok = true;
    ok &= err('f-name', name.length < 2 ? 'Please enter your name.' : '');
    ok &= err('f-phone', !/^[\d\s+-]{7,}$/.test(phone) ? 'Enter a valid phone number.' : '');
    ok &= err('f-email', !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) ? 'Enter a valid email.' : '');
    ok &= err('f-course', !course ? 'Please select a course.' : '');
    ok &= err('f-program', !program ? 'Please select a program.' : '');

    if (ok) {
      form.querySelectorAll('input, select, textarea, button').forEach(el => el.setAttribute('disabled', ''));
      // POST to backend; still show success if backend is down (data logged to console).
      const res = await apiPost('/inquiry/', { name, phone, email, course, program, message });
      console.log('Admission inquiry:', res.ok ? 'saved to backend' : 'backend unreachable — logged only', { name, phone, email, course, program });
      success.classList.remove('hidden');
      form.reset();
      setTimeout(() => { success.classList.add('hidden'); form.querySelectorAll('input, select, textarea, button').forEach(el => el.removeAttribute('disabled')); }, 5000);
    }
  });
}

/* ---------- Newsletter ---------- */
function initNewsletter() {
  const form = document.getElementById('newsletter-form');
  const msg = document.getElementById('newsletter-msg');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const email = form.querySelector('input[type="email"]').value.trim();
    if (email) await apiPost('/newsletter/', { email });
    msg.classList.remove('hidden');
    form.reset();
    setTimeout(() => msg.classList.add('hidden'), 4000);
  });
}
/* ---------- Chatbot ---------- */
function initChatbot() {
  const toggle   = document.getElementById('chatbot-toggle');
  const win      = document.getElementById('chatbot-window');
  const closeBtn = document.getElementById('chatbot-close');
  const form     = document.getElementById('chatbot-form');
  const input    = document.getElementById('chatbot-input');
  const messages = document.getElementById('chatbot-messages');
  const suggBox  = document.getElementById('chatbot-suggestions');
  let opened = false, greeted = false;
  let lastContextCourse = null;
  const CHAT_STORAGE_KEY = 'cs_chat_history';
  const CHAT_STATE_KEY = 'cs_chat_state';
  sessionStorage.removeItem(CHAT_STORAGE_KEY);
  sessionStorage.removeItem(CHAT_STATE_KEY);

  function saveHistory() {
    try {
      const msgs = [];
      messages.querySelectorAll('.chat-msg').forEach(el => {
        if (el.classList.contains('user')) {
          msgs.push({ type: 'user', text: el.textContent });
        } else if (el.classList.contains('bot')) {
          msgs.push({ type: 'bot', text: el.getAttribute('data-raw') || el.textContent });
        }
      });
      sessionStorage.setItem(CHAT_STORAGE_KEY, JSON.stringify(msgs));
      sessionStorage.setItem(CHAT_STATE_KEY, JSON.stringify({ opened, greeted, lastContextCourse }));
    } catch (e) {}
  }

  function restoreHistory() {
    try {
      const saved = sessionStorage.getItem(CHAT_STORAGE_KEY);
      const state = sessionStorage.getItem(CHAT_STATE_KEY);
      if (state) {
        const s = JSON.parse(state);
        greeted = s.greeted || false;
        lastContextCourse = s.lastContextCourse || null;
      }
      if (saved) {
        const msgs = JSON.parse(saved);
        if (msgs && msgs.length > 0) {
          msgs.forEach(m => {
            if (m.type === 'user') addUser(m.text, false);
            else addBot(m.text, false);
          });
          return true;
        }
      }
    } catch (e) {}
    return false;
  }

  const DEFAULT_SUGGESTIONS = [
    'List all courses', 'What are the fees?', 'Class schedule',
    'How to apply?', 'NAVTTC programs', 'Huawei certifications', 'Contact & location',
  ];

  function open() {
    win.classList.remove('hidden');
    win.classList.add('show', 'flex');
    toggle.querySelector('.chatbot-badge')?.remove();
    opened = true;
    if (!greeted) {
      greeted = true;
      const restored = restoreHistory();
      if (!restored) {
        addBot("Hello! 👋 I'm the CS Technologies assistant. Ask me about courses, fees, schedule, admissions, NAVTTC/Huawei programs, or contact info.");
      }
    }
    if (!suggBox.children.length) renderSuggestions(DEFAULT_SUGGESTIONS);
    input.focus();
    saveHistory();
  }
  function close() { win.classList.add('hidden'); win.classList.remove('show', 'flex'); opened = false; saveHistory(); }

  toggle.addEventListener('click', () => opened ? close() : open());
  closeBtn.addEventListener('click', close);

  function scrollDown() { messages.scrollTop = messages.scrollHeight; }

  function addUser(text, doSave) {
    const el = document.createElement('div');
    el.className = 'chat-msg user';
    el.textContent = text;
    messages.appendChild(el);
    scrollDown();
    if (doSave !== false) saveHistory();
  }
  function addBot(text, doSave) {
    const el = document.createElement('div');
    el.className = 'chat-msg bot';
    el.setAttribute('data-raw', text);
    if (typeof marked !== 'undefined' && typeof DOMPurify !== 'undefined') {
      if (!window._markedConfigured) {
        marked.setOptions({ breaks: true, gfm: true });
        window._markedConfigured = true;
      }
      const html = marked.parse(text);
      el.innerHTML = DOMPurify.sanitize(html, {
        ALLOWED_TAGS: ['p','br','strong','b','em','i','ul','ol','li','code','pre','a','blockquote','h1','h2','h3','h4','h5','h6','hr','table','thead','tbody','tr','th','td','span','del','s'],
        ALLOWED_ATTR: ['href','target','rel','class'],
      });
    } else {
      el.textContent = text;
    }
    messages.appendChild(el);
    scrollDown();
    if (doSave !== false) saveHistory();
  }
  function addTyping() {
    const el = document.createElement('div');
    el.className = 'chat-typing';
    el.id = 'chat-typing-indicator';
    el.innerHTML = '<span></span><span></span><span></span>';
    messages.appendChild(el);
    scrollDown();
  }
  function removeTyping() { document.getElementById('chat-typing-indicator')?.remove(); }

  function renderSuggestions(items) {
    suggBox.innerHTML = '';
    (items || []).slice(0, 5).forEach(s => {
      const chip = document.createElement('button');
      chip.type = 'button';
      chip.className = 'chat-suggestion';
      chip.textContent = s;
      chip.addEventListener('click', () => { send(s); });
      suggBox.appendChild(chip);
    });
  }

  function renderDetailButtons(userText, reply, contextCourse) {
    const t = userText.toLowerCase();
    const r = (reply || '').toLowerCase();
    const btns = [];

    const courseNames = (typeof courseData !== 'undefined' && courseData) ? courseData.map(c => c.title) : [];
    const matchedCourse = contextCourse || courseNames.find(c => r.includes(c.toLowerCase()) || t.includes(c.toLowerCase()));

    if (matchedCourse) {
      btns.push({ label: '💰 Fee Details', url: 'courses.html' });
      btns.push({ label: '📅 Schedule', url: 'schedule.html' });
      btns.push({ label: '📋 Syllabus', url: 'courses.html' });
      btns.push({ label: '⏱️ Duration', url: 'courses.html' });
      btns.push({ label: '📝 Enroll Now', url: 'enroll.html' });
    } else if (/fee|cost|price/.test(t) || /fee/.test(r)) {
      btns.push({ label: '💰 All Course Fees', url: 'courses.html' });
      btns.push({ label: '📅 Class Schedule', url: 'schedule.html' });
      btns.push({ label: '📝 Enroll', url: 'enroll.html' });
    } else if (/schedule|timing|class.*time/.test(t) || /schedule/.test(r)) {
      btns.push({ label: '📅 Full Schedule', url: 'schedule.html' });
      btns.push({ label: '💰 Fees', url: 'courses.html' });
      btns.push({ label: '📝 Enroll', url: 'enroll.html' });
    } else if (/course|program|list/.test(t) || courseNames.some(c => r.includes(c.toLowerCase()))) {
      btns.push({ label: '📚 View All Courses', url: 'courses.html' });
      btns.push({ label: '💰 Fees', url: 'courses.html' });
      btns.push({ label: '📅 Schedule', url: 'schedule.html' });
      btns.push({ label: '📝 Enroll', url: 'enroll.html' });
    } else if (/apply|admission|enroll|register/.test(t)) {
      btns.push({ label: '📝 Enroll Now', url: 'enroll.html' });
      btns.push({ label: '📞 Contact Info', url: 'contact.html' });
    } else if (/contact|address|phone|location/.test(t)) {
      btns.push({ label: '📞 Contact Page', url: 'contact.html' });
      btns.push({ label: '📝 Enroll', url: 'enroll.html' });
    } else if (/navttc|government|free/.test(t)) {
      btns.push({ label: '🏛️ Gov. Programs', url: 'government.html' });
      btns.push({ label: '🚀 Certifications', url: 'certifications.html' });
      btns.push({ label: '📝 Apply Now', url: 'enroll.html' });
    } else if (/huawei|hccda|hcia/.test(t)) {
      btns.push({ label: '🚀 Certifications', url: 'certifications.html' });
      btns.push({ label: '📝 Apply', url: 'enroll.html' });
    } else {
      btns.push({ label: '📚 Courses', url: 'courses.html' });
      btns.push({ label: '💰 Fees', url: 'courses.html' });
      btns.push({ label: '📅 Schedule', url: 'schedule.html' });
      btns.push({ label: '📝 Enroll', url: 'enroll.html' });
    }

    if (btns.length === 0) return;

    const container = document.createElement('div');
    container.className = 'chat-detail-btns';
    container.style.cssText = 'display:flex;flex-wrap:wrap;gap:.4rem;margin:.5rem 0 .25rem;';

    btns.slice(0, 5).forEach(b => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'chat-detail-btn';
      btn.textContent = b.label;
      btn.style.cssText = 'padding:.35rem .7rem;border-radius:.5rem;font-size:.78rem;font-weight:600;cursor:pointer;transition:all .2s;background:rgba(14,165,233,0.15);border:1px solid rgba(14,165,233,0.4);color:#38bdf8;';
      btn.addEventListener('mouseenter', () => { btn.style.background = '#0ea5e9'; btn.style.color = '#fff'; });
      btn.addEventListener('mouseleave', () => { btn.style.background = 'rgba(14,165,233,0.15)'; btn.style.color = '#38bdf8'; });
      if (b.url) {
        btn.addEventListener('click', () => { window.location.href = b.url; });
      } else {
        btn.addEventListener('click', () => { send(b.msg); });
      }
      container.appendChild(btn);
    });

    messages.appendChild(container);
    scrollDown();
  }

  async function send(text) {
    if (!text.trim()) return;
    addUser(text);
    input.value = '';
    suggBox.innerHTML = '';
    addTyping();

    const sendStart = Date.now();
    const res = await apiPost('/chat/', { message: text, context: lastContextCourse || '' });
    const elapsed = Date.now() - sendStart;
    const minDelay = 1500 + Math.random() * 1000;
    if (elapsed < minDelay) await new Promise(r => setTimeout(r, minDelay - elapsed));
    removeTyping();

    if (res.ok && res.data && res.data.reply) {
      if (res.data.context_course) lastContextCourse = res.data.context_course;
      else if (!text.toLowerCase().match(/fee|schedule|syllabus|duration|instructor/)) lastContextCourse = null;
      addBot(res.data.reply);
      renderDetailButtons(text, res.data.reply, res.data.context_course || lastContextCourse);
      renderSuggestions(res.data.suggestions || DEFAULT_SUGGESTIONS);
      // Show which model answered (if multiple were tried)
      if (res.data.model && res.data.models_tried) {
        const tried = res.data.models_tried.filter(m => m[1] === 'ok');
        if (tried.length > 0) {
          const modelLabel = document.createElement('div');
          modelLabel.className = 'chat-model-badge';
          modelLabel.style.cssText = 'font-size:.65rem;color:rgba(34,211,238,.6);text-align:right;margin:-.25rem 0 .5rem auto;padding:0 .5rem;';
          const names = { 'rule-based': 'Rule Engine', 'rag': 'RAG', 'openai': 'GPT-4o', 'gemini': 'Gemini', 'claude': 'Claude', 'deepseek': 'DeepSeek', 'groq': 'Groq Llama', 'mistral': 'Mistral', 'together': 'Together AI', 'cohere': 'Cohere', 'local-template': 'Local AI', 'emergency-fallback': 'Fallback' };
          modelLabel.textContent = '⚡ ' + (names[res.data.model] || res.data.model);
          const msgs = document.getElementById('chatbot-messages');
          msgs.appendChild(modelLabel);
          msgs.scrollTop = msgs.scrollHeight;
        }
      }

    } else {
      // Fallback: simple local responses if backend is down
      addBot(localReply(text));
      renderSuggestions(DEFAULT_SUGGESTIONS);
    }
  }

  // Minimal offline fallback so the bot still works without the backend
  function localReply(m) {
    const t = m.toLowerCase();
    if (/hi|hello|salam|hey/.test(t)) return "Hello! 👋 I can help with courses, fees, schedule, admissions, NAVTTC/Huawei, and contact info. (Backend offline — answers are limited.)";
    if (/fee|cost|price/.test(t)) return "Please visit the Courses section for fee details, or start the backend for full info.";
    if (/course|program/.test(t)) return "We offer 30+ courses in Programming, Web, Networking, Cybersecurity, Graphics & Office. See the Courses section!";
    if (/apply|admission|enroll/.test(t)) return "Fill the Admission Inquiry form in the Contact section, or visit our campus. Mon–Sat, 9 AM–9 PM.";
    if (/contact|address|phone|location/.test(t)) return "📍 D-31, Near Jinnah Institute, D Block, Satellite Town, Rawalpindi. Phone/WhatsApp: 0337-0100454. Mon–Sat 9AM–9PM.";
    if (/navttc|government/.test(t)) return "🏛️ NAVTTC offers free 3–6 month courses with stipend for ages 18–40. Select 'NAVTTC' in the admission form.";
    if (/huawei|hccda|hcia/.test(t)) return "🚀 Huawei 100% Free International Certification Trainings! Courses: HCCDA-AI (Artificial Intelligence), HCCDA-TE (Tech Essentials), HCCDA-SA (Solution Architect). Weekend classes available. Last date to apply: 25th August 2026. Apply at #enroll!";
    if (/android|mobile.*app/.test(t)) return "📱 Android App Development! Trainer: Mr. Jahanzeb Afsar. Start: 16th Nov 2026, 4:00–5:00 PM. On-Campus/Online. Register at #enroll or WhatsApp 03370100454.";
    if (/data.*analyt/.test(t)) return "📊 Data Analytics Course! Trainer: Engr. Aamir Jamil. Start: 12th Nov 2026, 5:00–6:00 PM. On-Campus/Online. Register at #enroll!";
    if (/full.*stack|web.*dev/.test(t)) return "💻 Full Stack Web Development! Trainer: Mr. Jahanzeb Afsar. Start: 16th Nov 2026, 4:00–5:00 PM. On-Campus/Online. Register at #enroll!";
    if (/cyber|security/.test(t)) return "🛡️ Cyber Security Course! Trainer: Mr. Huzaifa. Start: 3rd Nov 2026, 6:00–7:00 PM. On-Campus/Online. Register at #enroll!";
    if (/\bai\b|artificial.*intel|machine.*learn/.test(t)) return "🤖 AI Professional Course! Trainer: Ms. Ayesha Batool. Start: 11th Nov 2026, 6:00–7:00 PM. On-Campus/Online. Register at #enroll!";
    return "I'm here to help! Try asking about courses, fees, schedule, admissions, or contact info. (Backend offline — start Django for full answers.)";
  }

  form.addEventListener('submit', e => { e.preventDefault(); send(input.value); });

  // Auto-restore: if chatbot was open on previous page, reopen with history
  try {
    const state = sessionStorage.getItem(CHAT_STATE_KEY);
    if (state) {
      const s = JSON.parse(state);
      if (s.opened) { open(); }
    }
  } catch (e) {}

  // Subtle nudge: gently bounce the toggle if user hasn't opened after 8s
  setTimeout(() => { if (!opened) { toggle.style.animation = 'chatbotNudge 1s 3'; } }, 8000);
}
/* ---------- Student Application (multi-step) ---------- */
function initApplicationForm() {
  const enrollSection = document.getElementById('enroll');
  const form = document.getElementById('application-form');
  if (!form) return;
  const successDiv = document.getElementById('application-success');
  const steps = form.querySelectorAll('.app-step');
  const dots = enrollSection.querySelectorAll('.app-step-dot');
  const progress = document.getElementById('app-progress');
  const progressBar = enrollSection.querySelector('.app-step-indicator')?.parentElement;
  let currentStep = 1;
  const totalSteps = 4;

  // Populate course dropdown
  const courseSelect = form.querySelector('select[name="course"]');
  if (courseSelect && courses.length) {
    courses.forEach(c => { const opt = document.createElement('option'); opt.value = c.title; opt.textContent = c.title; courseSelect.appendChild(opt); });
  }

  function showStep(n) {
    currentStep = n;
    steps.forEach(s => s.classList.toggle('hidden', +s.dataset.step !== n));
    dots.forEach((d, i) => {
      const stepNum = i + 1;
      if (stepNum <= n) { d.classList.add('bg-brand-cyan', 'text-brand-navy'); d.classList.remove('bg-white/10', 'text-slate-400'); }
      else { d.classList.remove('bg-brand-cyan', 'text-brand-navy'); d.classList.add('bg-white/10', 'text-slate-400'); }
    });
    progress.style.width = (n / totalSteps * 100) + '%';
    if (n === 4) buildReview();
  }

  function buildReview() {
    const data = new FormData(form);
    const fields = [
      ['name', 'Full Name'], ['father_name', "Father's Name"], ['cnic', 'CNIC'], ['dob', 'DOB'],
      ['gender', 'Gender'], ['phone', 'Phone'], ['email', 'Email'], ['city', 'City'], ['address', 'Address'],
      ['qualification', 'Qualification'], ['education_institute', 'Institute'], ['graduation_year', 'Grad Year'], ['percentage', 'Percentage/GPA'],
      ['course', 'Course'], ['program', 'Program'], ['preferred_batch', 'Batch'], ['preferred_mode', 'Mode'],
      ['payment_method', 'Payment'], ['message', 'Message'],
    ];
    const review = document.getElementById('app-review');
    review.innerHTML = fields.map(([key, label]) => {
      let val = (data.get(key) || '').toString();
      if (!val) val = '<span class="text-slate-500">—</span>';
      return `<div class="flex justify-between gap-2"><span class="text-slate-400">${label}:</span><span class="text-right font-medium">${val}</span></div>`;
    }).join('');
  }

  function validateStep(n) {
    const step = form.querySelector(`.app-step[data-step="${n}"]`);
    const required = step.querySelectorAll('[required]');
    let ok = true;
    required.forEach(input => {
      if (!input.value.trim()) { input.classList.add('invalid'); ok = false; }
      else { input.classList.remove('invalid'); }
    });
    return ok;
  }

  form.addEventListener('click', e => {
    if (e.target.closest('.app-next')) { if (validateStep(currentStep)) showStep(Math.min(currentStep + 1, totalSteps)); }
    if (e.target.closest('.app-prev')) { showStep(Math.max(currentStep - 1, 1)); }
  });

  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (!validateStep(3)) { showStep(3); return; }
    const data = Object.fromEntries(new FormData(form).entries());
    if (!data.dob) delete data.dob;
    form.querySelectorAll('input, select, textarea, button').forEach(el => el.setAttribute('disabled', ''));
    const res = await apiPost('/apply/', data);
    form.querySelectorAll('input, select, textarea, button').forEach(el => el.removeAttribute('disabled'));
    if (res.ok && res.data && res.data.success) {
      form.classList.add('hidden');
      if (progressBar) progressBar.classList.add('hidden');
      document.getElementById('application-id-display').textContent = res.data.application_id;
      successDiv.classList.remove('hidden');
    } else {
      const errors = res.data && res.data.errors ? Object.entries(res.data.errors).map(([k, v]) => `${k}: ${v}`).join('; ') : 'Submission failed. Please try again.';
      alert('Application error: ' + errors);
    }
  });

  function resetForm() {
    form.reset();
    form.classList.remove('hidden');
    if (progressBar) progressBar.classList.remove('hidden');
    successDiv.classList.add('hidden');
    showStep(1);
  }

  document.getElementById('application-close-success').addEventListener('click', resetForm);
  showStep(1);
}

/* ---------- Track Application Status ---------- */
function initTrackStatus() {
  const btn = document.getElementById('track-btn');
  const input = document.getElementById('track-id');
  const result = document.getElementById('track-result');

  btn.addEventListener('click', async () => {
    const id = input.value.trim();
    if (!id) { result.innerHTML = '<span class="text-red-400">Please enter your Application ID.</span>'; return; }
    result.innerHTML = '<span class="text-brand-cyan"><i class="fa-solid fa-spinner fa-spin mr-1"></i>Checking...</span>';
    const res = await apiFetch('/apply/' + id + '/');
    if (res.ok && res.data && res.data.found) {
      const statusColors = { pending: 'text-yellow-400', under_review: 'text-blue-400', approved: 'text-green-400', rejected: 'text-red-400', enrolled: 'text-brand-cyan' };
      const statusLabels = { pending: 'Pending Review', under_review: 'Under Review', approved: 'Approved', rejected: 'Rejected', enrolled: 'Enrolled' };
      const color = statusColors[res.data.status] || 'text-slate-300';
      const label = statusLabels[res.data.status] || res.data.status;
      result.innerHTML = `
        <div class="glass rounded-xl p-3 space-y-1">
          <div class="flex justify-between"><span class="text-slate-400">Applicant:</span><span class="font-semibold">${res.data.name}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">Course:</span><span class="font-semibold">${res.data.course}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">Program:</span><span class="font-semibold">${res.data.program}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">Status:</span><span class="font-bold ${color}">${label}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">Applied:</span><span class="text-xs">${new Date(res.data.created_at).toLocaleDateString()}</span></div>
        </div>`;
    } else {
      result.innerHTML = '<span class="text-red-400"><i class="fa-solid fa-circle-exclamation mr-1"></i>' + ((res.data && res.data.message) || 'Application not found.') + '</span>';
    }
  });

  input.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); btn.click(); } });
}