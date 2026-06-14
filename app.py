import json
import streamlit as st
from abc import ABC, abstractmethod
from pathlib import Path

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SchoolSync",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Syne:wght@700;800&display=swap');

/* Base */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }

/* Background */
.stApp {
    background: #0f1117;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #13151f !important;
    border-right: 1px solid #1e2130;
}
[data-testid="stSidebar"] * { color: #c9d1e0 !important; }

/* Brand header */
.brand {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.5px;
    margin-bottom: 0.2rem;
}
.brand span { color: #6c63ff; }
.brand-sub {
    font-size: 0.72rem;
    color: #5a6070;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 2rem;
}

/* Stat cards */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin-bottom: 2rem;
}
.stat-card {
    background: #13151f;
    border: 1px solid #1e2130;
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    position: relative;
    overflow: hidden;
}
.stat-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
}
.stat-card.purple::before { background: #6c63ff; }
.stat-card.teal::before   { background: #00c9a7; }
.stat-card.amber::before  { background: #f7b731; }

.stat-label {
    font-size: 0.72rem;
    color: #5a6070;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 0.4rem;
}
.stat-value {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #ffffff;
    line-height: 1;
}
.stat-icon { font-size: 1.4rem; float: right; margin-top: -2.2rem; }

/* Section heading */
.section-heading {
    font-family: 'Syne', sans-serif;
    font-size: 1.25rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 1.2rem;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid #1e2130;
}

/* Success / error banners */
.banner-success {
    background: #0a1f1a;
    border: 1px solid #00c9a7;
    border-radius: 8px;
    padding: 0.9rem 1.2rem;
    color: #00c9a7;
    font-size: 0.88rem;
    margin-top: 1rem;
}
.banner-error {
    background: #1f0a0a;
    border: 1px solid #ff5c6a;
    border-radius: 8px;
    padding: 0.9rem 1.2rem;
    color: #ff5c6a;
    font-size: 0.88rem;
    margin-top: 1rem;
}

/* Student / teacher card */
.person-card {
    background: #13151f;
    border: 1px solid #1e2130;
    border-radius: 12px;
    padding: 1.4rem;
    margin-bottom: 1rem;
}
.person-name {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 0.3rem;
}
.person-meta {
    font-size: 0.8rem;
    color: #5a6070;
    margin-bottom: 0.8rem;
}
.badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 0.2rem 0.7rem;
    border-radius: 999px;
    margin-right: 0.4rem;
    margin-bottom: 0.4rem;
}
.badge-purple { background: #1c1836; color: #6c63ff; }
.badge-teal   { background: #0a1f1a; color: #00c9a7; }
.badge-amber  { background: #1f1800; color: #f7b731; }

/* Streamlit widget overrides */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {
    background: #13151f !important;
    border: 1px solid #1e2130 !important;
    border-radius: 8px !important;
    color: #c9d1e0 !important;
}
.stButton > button {
    background: #6c63ff !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.4rem !important;
    transition: opacity 0.15s;
}
.stButton > button:hover { opacity: 0.85 !important; }

label, .stMarkdown p { color: #c9d1e0 !important; }
.stTabs [data-baseweb="tab"] { color: #5a6070 !important; }
.stTabs [aria-selected="true"] { color: #6c63ff !important; border-bottom-color: #6c63ff !important; }

/* Nav radio as pill buttons */
[data-testid="stSidebar"] .stRadio > div {
    gap: 0.3rem;
}
[data-testid="stSidebar"] .stRadio label {
    display: block;
    padding: 0.55rem 1rem;
    border-radius: 8px;
    cursor: pointer;
    transition: background 0.15s;
    font-size: 0.9rem !important;
}
[data-testid="stSidebar"] .stRadio label:hover { background: #1e2130; }
</style>
""", unsafe_allow_html=True)

# ─── Data Layer ────────────────────────────────────────────────────────────────
DATABASE = "school_data.json"

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            content = f.read()
            if content:
                return json.loads(content)
    return {"students": [], "teachers": []}

def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)

def validate_email(email):
    return "@" in email and "." in email

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="brand">School<span>Sync</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-sub">Management System</div>', unsafe_allow_html=True)

    nav = st.radio(
        "Navigation",
        ["🏠  Dashboard", "🎓  Register Student", "👨‍🏫  Register Teacher",
         "📝  Add Grades", "🔍  Student Details", "🔍  Teacher Details", "📋  All Records"],
        label_visibility="collapsed",
    )

# ─── Load data ─────────────────────────────────────────────────────────────────
data = load_data()
page = nav.split("  ", 1)[1]   # strip emoji prefix

# ─── Dashboard ─────────────────────────────────────────────────────────────────
if page == "Dashboard":
    st.markdown('<h1 style="font-family:Syne,sans-serif;font-size:2rem;color:#fff;margin-bottom:0.2rem;">Dashboard</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5a6070;margin-bottom:1.8rem;font-size:0.9rem;">Everything at a glance</p>', unsafe_allow_html=True)

    students = data["students"]
    teachers = data["teachers"]

    total_grades = sum(len(s["grades"]) for s in students)
    all_avgs = []
    for s in students:
        if s["grades"]:
            all_avgs.append(sum(s["grades"].values()) / len(s["grades"]))
    overall_avg = round(sum(all_avgs) / len(all_avgs), 1) if all_avgs else 0

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card purple">
            <div class="stat-label">Total Students</div>
            <div class="stat-value">{len(students)}</div>
            <div class="stat-icon">🎓</div>
        </div>
        <div class="stat-card teal">
            <div class="stat-label">Total Teachers</div>
            <div class="stat-value">{len(teachers)}</div>
            <div class="stat-icon">👨‍🏫</div>
        </div>
        <div class="stat-card amber">
            <div class="stat-label">Class Average</div>
            <div class="stat-value">{overall_avg}</div>
            <div class="stat-icon">📊</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-heading">Recent Students</div>', unsafe_allow_html=True)
        if students:
            for s in students[-4:][::-1]:
                grades = s["grades"]
                avg = round(sum(grades.values()) / len(grades), 1) if grades else "—"
                subjects_html = "".join(
                    f'<span class="badge badge-purple">{subj}: {m}</span>'
                    for subj, m in list(grades.items())[:3]
                )
                st.markdown(f"""
                <div class="person-card">
                    <div class="person-name">{s['name']}</div>
                    <div class="person-meta">Roll #{s['roll_no']} &nbsp;·&nbsp; {s['email']}</div>
                    {subjects_html}
                    <div style="margin-top:0.5rem;font-size:0.8rem;color:#5a6070;">
                        Avg Score: <span style="color:#6c63ff;font-weight:600;">{avg}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#5a6070;font-size:0.88rem;">No students registered yet.</p>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="section-heading">Recent Teachers</div>', unsafe_allow_html=True)
        if teachers:
            for t in teachers[-4:][::-1]:
                st.markdown(f"""
                <div class="person-card">
                    <div class="person-name">{t['name']}</div>
                    <div class="person-meta">ID: {t['emp_id']} &nbsp;·&nbsp; {t['email']}</div>
                    <span class="badge badge-teal">{t['subject']}</span>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#5a6070;font-size:0.88rem;">No teachers registered yet.</p>', unsafe_allow_html=True)

# ─── Register Student ───────────────────────────────────────────────────────────
elif page == "Register Student":
    st.markdown('<h1 style="font-family:Syne,sans-serif;font-size:2rem;color:#fff;margin-bottom:0.2rem;">Register Student</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5a6070;margin-bottom:1.8rem;font-size:0.9rem;">Add a new student to the system</p>', unsafe_allow_html=True)

    with st.form("reg_student"):
        c1, c2 = st.columns(2)
        name     = c1.text_input("Full Name")
        age      = c2.number_input("Age", min_value=1, max_value=100, step=1)
        email    = c1.text_input("Email Address")
        roll_no  = c2.text_input("Roll Number")
        submitted = st.form_submit_button("Register Student")

    if submitted:
        if not name or not email or not roll_no:
            st.markdown('<div class="banner-error">⚠️  All fields are required.</div>', unsafe_allow_html=True)
        elif not validate_email(email):
            st.markdown('<div class="banner-error">⚠️  Please enter a valid email address.</div>', unsafe_allow_html=True)
        elif any(s["roll_no"] == roll_no for s in data["students"]):
            st.markdown('<div class="banner-error">⚠️  A student with this roll number already exists.</div>', unsafe_allow_html=True)
        else:
            data["students"].append({
                "name": name, "age": int(age),
                "email": email, "roll_no": roll_no, "grades": {}
            })
            save_data(data)
            st.markdown(f'<div class="banner-success">✅  Student <strong>{name}</strong> registered successfully!</div>', unsafe_allow_html=True)

# ─── Register Teacher ───────────────────────────────────────────────────────────
elif page == "Register Teacher":
    st.markdown('<h1 style="font-family:Syne,sans-serif;font-size:2rem;color:#fff;margin-bottom:0.2rem;">Register Teacher</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5a6070;margin-bottom:1.8rem;font-size:0.9rem;">Add a new teacher to the system</p>', unsafe_allow_html=True)

    with st.form("reg_teacher"):
        c1, c2 = st.columns(2)
        name    = c1.text_input("Full Name")
        age     = c2.number_input("Age", min_value=18, max_value=100, step=1)
        email   = c1.text_input("Email Address")
        subject = c2.text_input("Subject")
        emp_id  = c1.text_input("Employee ID")
        submitted = st.form_submit_button("Register Teacher")

    if submitted:
        if not name or not email or not emp_id or not subject:
            st.markdown('<div class="banner-error">⚠️  All fields are required.</div>', unsafe_allow_html=True)
        elif not validate_email(email):
            st.markdown('<div class="banner-error">⚠️  Please enter a valid email address.</div>', unsafe_allow_html=True)
        elif any(t["emp_id"] == emp_id for t in data["teachers"]):
            st.markdown('<div class="banner-error">⚠️  A teacher with this Employee ID already exists.</div>', unsafe_allow_html=True)
        else:
            data["teachers"].append({
                "name": name, "age": int(age),
                "email": email, "subject": subject, "emp_id": emp_id
            })
            save_data(data)
            st.markdown(f'<div class="banner-success">✅  Teacher <strong>{name}</strong> registered successfully!</div>', unsafe_allow_html=True)

# ─── Add Grades ─────────────────────────────────────────────────────────────────
elif page == "Add Grades":
    st.markdown('<h1 style="font-family:Syne,sans-serif;font-size:2rem;color:#fff;margin-bottom:0.2rem;">Add Grades</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5a6070;margin-bottom:1.8rem;font-size:0.9rem;">Record subject marks for a student</p>', unsafe_allow_html=True)

    if not data["students"]:
        st.markdown('<div class="banner-error">⚠️  No students registered yet. Please register a student first.</div>', unsafe_allow_html=True)
    else:
        student_options = {f"{s['name']} (#{s['roll_no']})": s["roll_no"] for s in data["students"]}
        with st.form("add_grade"):
            selected = st.selectbox("Select Student", list(student_options.keys()))
            c1, c2  = st.columns(2)
            subject = c1.text_input("Subject")
            marks   = c2.number_input("Marks", min_value=0.0, max_value=100.0, step=0.5)
            submitted = st.form_submit_button("Add Grade")

        if submitted:
            if not subject:
                st.markdown('<div class="banner-error">⚠️  Please enter a subject name.</div>', unsafe_allow_html=True)
            else:
                roll_no = student_options[selected]
                for s in data["students"]:
                    if s["roll_no"] == roll_no:
                        s["grades"][subject] = marks
                        save_data(data)
                        st.markdown(f'<div class="banner-success">✅  Grade added: <strong>{subject}</strong> → {marks}</div>', unsafe_allow_html=True)
                        break

# ─── Student Details ────────────────────────────────────────────────────────────
elif page == "Student Details":
    st.markdown('<h1 style="font-family:Syne,sans-serif;font-size:2rem;color:#fff;margin-bottom:0.2rem;">Student Details</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5a6070;margin-bottom:1.8rem;font-size:0.9rem;">View a student\'s profile and grades</p>', unsafe_allow_html=True)

    if not data["students"]:
        st.markdown('<div class="banner-error">⚠️  No students registered yet.</div>', unsafe_allow_html=True)
    else:
        student_options = {f"{s['name']} (#{s['roll_no']})": s for s in data["students"]}
        selected = st.selectbox("Select Student", list(student_options.keys()))
        s = student_options[selected]
        grades = s["grades"]
        avg = round(sum(grades.values()) / len(grades), 1) if grades else 0

        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown(f"""
            <div class="person-card">
                <div class="person-name">{s['name']}</div>
                <div class="person-meta">{s['email']}</div>
                <span class="badge badge-purple">Roll #{s['roll_no']}</span>
                <span class="badge badge-amber">Age {s['age']}</span>
                <div style="margin-top:1rem;font-size:0.8rem;color:#5a6070;">Overall Average</div>
                <div style="font-family:Syne,sans-serif;font-size:2rem;font-weight:800;color:#6c63ff;">{avg}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="section-heading">Grades</div>', unsafe_allow_html=True)
            if grades:
                for subj, mark in grades.items():
                    pct = min(mark, 100)
                    color = "#00c9a7" if mark >= 75 else "#f7b731" if mark >= 50 else "#ff5c6a"
                    st.markdown(f"""
                    <div style="margin-bottom:0.8rem;">
                        <div style="display:flex;justify-content:space-between;margin-bottom:0.25rem;">
                            <span style="color:#c9d1e0;font-size:0.88rem;">{subj}</span>
                            <span style="color:{color};font-weight:600;font-size:0.88rem;">{mark}</span>
                        </div>
                        <div style="background:#1e2130;border-radius:999px;height:6px;">
                            <div style="background:{color};width:{pct}%;height:6px;border-radius:999px;"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.markdown('<p style="color:#5a6070;font-size:0.88rem;">No grades recorded yet.</p>', unsafe_allow_html=True)

# ─── Teacher Details ────────────────────────────────────────────────────────────
elif page == "Teacher Details":
    st.markdown('<h1 style="font-family:Syne,sans-serif;font-size:2rem;color:#fff;margin-bottom:0.2rem;">Teacher Details</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5a6070;margin-bottom:1.8rem;font-size:0.9rem;">View a teacher\'s profile</p>', unsafe_allow_html=True)

    if not data["teachers"]:
        st.markdown('<div class="banner-error">⚠️  No teachers registered yet.</div>', unsafe_allow_html=True)
    else:
        teacher_options = {f"{t['name']} (ID: {t['emp_id']})": t for t in data["teachers"]}
        selected = st.selectbox("Select Teacher", list(teacher_options.keys()))
        t = teacher_options[selected]

        st.markdown(f"""
        <div class="person-card" style="max-width:420px;">
            <div class="person-name">{t['name']}</div>
            <div class="person-meta">{t['email']}</div>
            <span class="badge badge-teal">{t['subject']}</span>
            <span class="badge badge-amber">Age {t['age']}</span>
            <div style="margin-top:1rem;font-size:0.8rem;color:#5a6070;">Employee ID</div>
            <div style="font-family:Syne,sans-serif;font-size:1.4rem;font-weight:700;color:#00c9a7;">{t['emp_id']}</div>
        </div>
        """, unsafe_allow_html=True)

# ─── All Records ────────────────────────────────────────────────────────────────
elif page == "All Records":
    st.markdown('<h1 style="font-family:Syne,sans-serif;font-size:2rem;color:#fff;margin-bottom:0.2rem;">All Records</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5a6070;margin-bottom:1.8rem;font-size:0.9rem;">Complete database view</p>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["🎓  Students", "👨‍🏫  Teachers"])

    with tab1:
        if data["students"]:
            for s in data["students"]:
                grades = s["grades"]
                avg = round(sum(grades.values()) / len(grades), 1) if grades else "—"
                subjects_html = "".join(
                    f'<span class="badge badge-purple">{subj}: {m}</span>'
                    for subj, m in grades.items()
                )
                st.markdown(f"""
                <div class="person-card">
                    <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                        <div>
                            <div class="person-name">{s['name']}</div>
                            <div class="person-meta">Roll #{s['roll_no']} &nbsp;·&nbsp; {s['email']} &nbsp;·&nbsp; Age {s['age']}</div>
                            {subjects_html if subjects_html else '<span style="color:#5a6070;font-size:0.8rem;">No grades yet</span>'}
                        </div>
                        <div style="text-align:right;">
                            <div style="font-size:0.72rem;color:#5a6070;text-transform:uppercase;letter-spacing:1px;">Average</div>
                            <div style="font-family:Syne,sans-serif;font-size:1.6rem;font-weight:800;color:#6c63ff;">{avg}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#5a6070;">No students registered yet.</p>', unsafe_allow_html=True)

    with tab2:
        if data["teachers"]:
            for t in data["teachers"]:
                st.markdown(f"""
                <div class="person-card">
                    <div class="person-name">{t['name']}</div>
                    <div class="person-meta">ID: {t['emp_id']} &nbsp;·&nbsp; {t['email']} &nbsp;·&nbsp; Age {t['age']}</div>
                    <span class="badge badge-teal">{t['subject']}</span>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#5a6070;">No teachers registered yet.</p>', unsafe_allow_html=True)