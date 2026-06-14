import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="CareerAI Pro", page_icon="🚀")

st.sidebar.title("🚀 CareerAI Pro")
st.sidebar.write("Smart Resume & Placement Assistant")

st.title("🚀 CareerAI Pro - Smart Placement Assistant")

uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type="pdf")

if uploaded_file is not None:
    pdf = PdfReader(uploaded_file)
    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    st.subheader("📄 Resume Content")
    st.write(text[:1000])

    # AI Resume Analysis
    st.subheader("🤖 AI Resume Analysis")

    strengths = []
    missing = []
    suggestions = []

    if "python" in text.lower():
        strengths.append("Python programming skills found")
    else:
        missing.append("Python")

    if "sql" in text.lower():
        strengths.append("Database knowledge found")
    else:
        missing.append("SQL")

    if "project" in text.lower():
        strengths.append("Project experience found")
    else:
        missing.append("Projects")

    if "html" in text.lower():
        strengths.append("Web development skills found")

    st.write("### ✅ Strengths")
    for item in strengths:
        st.write("•", item)

    st.write("### ⚠️ Missing Skills")
    if len(missing) == 0:
        st.write("No major missing skills found")
    else:
        for item in missing:
            st.write("•", item)

    st.write("### 🚀 Suggestions")

    if "python" not in text.lower():
        suggestions.append("Learn Python")

    if "sql" not in text.lower():
        suggestions.append("Learn SQL")

    if "git" not in text.lower():
        suggestions.append("Learn Git & GitHub")

    if "dsa" not in text.lower():
        suggestions.append("Practice DSA")

    for item in suggestions:
        st.write("•", item)

    st.write("### 💼 Best Job Role")

    if "python" in text.lower() and "sql" in text.lower():
        st.success("Python Developer")
    elif "html" in text.lower():
        st.success("Web Developer")
    else:
        st.success("Software Engineer Trainee")

    # Resume Score
    score = 0

    if "python" in text.lower():
        score += 30

    if "sql" in text.lower():
        score += 20

    if "project" in text.lower():
        score += 30

    if "html" in text.lower():
        score += 20

    st.subheader("📊 Resume Score")
    st.success(f"{score}/100")
    st.progress(score)

    # ATS Score
    st.subheader("🤖 ATS Compatibility")

    ats_score = score

    if "email" in text.lower():
        ats_score += 5

    if "phone" in text.lower():
        ats_score += 5

    ats_score = min(ats_score, 100)

    st.success(f"ATS Score: {ats_score}/100")

    # Placement Readiness
    st.subheader("🎯 Placement Readiness")

    if score >= 80:
        st.success("Ready for Placements")
    elif score >= 60:
        st.warning("Almost Ready")
    else:
        st.error("Need More Preparation")

    # Resume Improvement Tips
    st.subheader("🚀 Resume Improvement Tips")

    tips = []

    if "python" not in text.lower():
        tips.append("Add Python skills")

    if "project" not in text.lower():
        tips.append("Add at least 2 projects")

    if "git" not in text.lower():
        tips.append("Add Git/GitHub experience")

    if len(tips) == 0:
        st.success("Your resume looks good!")
    else:
        for tip in tips:
            st.write("•", tip)

    # Resume Feedback
    st.subheader("📝 Resume Feedback")

    if "python" in text.lower():
        st.success("Python skill found")
    else:
        st.warning("Add Python skill")

    if "project" in text.lower():
        st.success("Project section found")
    else:
        st.warning("Add at least one project")

    # Recommended Roles
    st.subheader("🎯 Recommended Roles")

    if "python" in text.lower():
        st.write("✅ Python Developer")

    if "html" in text.lower():
        st.write("✅ Web Developer")

    if "sql" in text.lower():
        st.write("✅ Data Analyst")

    # Job Recommendations
    st.subheader("💼 Job Recommendations")

    if "python" in text.lower():
        st.info("Python Developer | Salary: 4-10 LPA")

    if "html" in text.lower():
        st.info("Web Developer | Salary: 3-8 LPA")

    if "sql" in text.lower():
        st.info("Data Analyst | Salary: 4-12 LPA")

    # Skill Gap Analysis
    st.subheader("📚 Skill Gap Analysis")

    if "sql" not in text.lower():
        st.warning("Learn SQL")

    if "git" not in text.lower():
        st.warning("Learn Git")

    if "dsa" not in text.lower():
        st.warning("Learn Data Structures and Algorithms")

    # Interview Questions
    st.subheader("🎤 Interview Questions")

    if "python" in text.lower():
        st.write("1. What is Python?")
        st.write("2. Difference between List and Tuple?")
        st.write("3. What is OOPs?")

    if "sql" in text.lower():
        st.write("4. What is Primary Key?")
        st.write("5. Difference between WHERE and HAVING?")

name = st.text_input("Enter Your Name")

skills = st.text_area(
    "Enter Your Skills",
    "Python, Data Structures and Algorithms, OOPs, DBMS, SQL, Git, HTML, CSS"
)

if st.button("Analyze"):
    st.write(f"Hello {name}")

    if "python" in skills.lower():
        st.success("Python Developer Role Recommended")
    else:
        st.warning("Learn Python for better placement opportunities")

    st.subheader("📈 Career Suggestions")

    if "html" in skills.lower():
        st.write("• Learn JavaScript")
        st.write("• Learn React")
        st.write("• Build Web Projects")

    if "python" in skills.lower():
        st.write("• Learn DSA")
        st.write("• Learn SQL")
        st.write("• Practice Aptitude")
        #test change
        