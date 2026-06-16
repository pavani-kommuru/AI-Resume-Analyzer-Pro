import streamlit as st
import pdfplumber

st.set_page_config(
    page_title="AI Resume Analyzer Pro",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

.title {
    text-align: center;
    color: #1565C0;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 18px;
}

.score {
    font-size: 28px;
    font-weight: bold;
    color: green;
}

div[data-testid="stMetric"] {
    background-color: #ffffff;
    padding: 15px;
    border-radius: 10px;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<div class='title'>📄 AI Resume Analyzer Pro</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Upload your resume and compare it with a Job Description</div>",
    unsafe_allow_html=True
)

st.write("")

uploaded_file = st.file_uploader(
    "📤 Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "💼 Enter Job Description",
    placeholder="Example: Python SQL Machine Learning HTML CSS JavaScript"
)

if uploaded_file:

    st.balloons()

    st.success("✅ Resume Uploaded Successfully!")

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    skills = [
        "Python",
        "Java",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "C++",
        "Machine Learning",
        "Data Science",
        "Pandas",
        "NumPy",
        "Git",
        "React",
        "Node.js"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    match_percentage = (len(found_skills) / len(skills)) * 100

    resume_score = min(len(found_skills) * 15, 100)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🛠️ Skills Found", len(found_skills))

    with col2:
        st.metric(
            "📊 Match %",
            f"{match_percentage:.2f}%"
        )

    with col3:
        st.metric(
            "⭐ Resume Score",
            f"{resume_score}/100"
        )

    st.subheader("⭐ Resume Score")

    st.progress(resume_score / 100)

    if resume_score < 50:
        st.warning(
            "Add more technical skills to improve your resume."
        )
    elif resume_score < 80:
        st.info(
            "Good resume. Add projects and certifications."
        )
    else:
        st.success(
            "Excellent resume!"
        )

    st.subheader("🛠️ Skills Found")

    if found_skills:
        for skill in found_skills:
            st.success(skill)
    else:
        st.error("No predefined skills found.")

    if job_description:

        matched_words = 0

        for word in job_description.split():
            if word.lower() in text.lower():
                matched_words += 1

        jd_match = (
            matched_words /
            len(job_description.split())
        ) * 100

        st.subheader("💼 Job Description Match")

        st.progress(jd_match / 100)

        st.write(  f"Match Percentage: {jd_match:.2f}%"
        )

        missing_skills = []

        for word in job_description.split():
            if word.lower() not in text.lower():
                missing_skills.append(word)

        st.subheader("❌ Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.error(skill)
        else:
            st.success(
                "🎉 No Missing Skills Found!"
            )

    with st.expander("📄 View Resume Text"):
        st.write(text)