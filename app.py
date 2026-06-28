import streamlit as st

from utils import (
    extract_text,
    clean_text,
    extract_skills,
    calculate_skill_match
)

from embeddings import semantic_similarity
from ats import calculate_ats


# ------------------ PAGE CONFIG ------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ------------------ TITLE ------------------

st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume and compare it with a job description using SBERT semantic similarity and ATS scoring."
)


# ------------------ INPUTS ------------------

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Job Description",
    height=250,
    placeholder="Paste the job description here..."
)

analyze = st.button("🚀 Analyze Resume")


# ------------------ ANALYSIS ------------------

if analyze:

    if uploaded_file is None:
        st.error("Please upload a resume.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:

        with st.spinner("Analyzing Resume..."):

            resume_text = extract_text(uploaded_file)
            resume_text = clean_text(resume_text)

            cleaned_jd = clean_text(job_description)

            resume_skills = extract_skills(resume_text)
            jd_skills = extract_skills(cleaned_jd)
            

            skill_score = calculate_skill_match(
                resume_skills,
                jd_skills
            )
            semantic_score = semantic_similarity(
                resume_text,
                cleaned_jd
            ) * 100

            ats_score = calculate_ats(
                semantic_score,
                skill_score
            )



        st.success("Analysis Completed Successfully!")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "ATS Score",
                f"{ats_score:.2f}%"
            )

        with col2:
            st.metric(
                "Semantic Similarity",
                f"{semantic_score:.2f}%"
            )

        with col3:
            st.metric(
                "Skill Match",
                f"{skill_score:.2f}%"
            )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Resume Skills")
            st.write(resume_skills)

        with col2:
            st.subheader("📋 Job Description Skills")
            st.write(jd_skills)

        st.divider()

        matched_skills = list(set(resume_skills) & set(jd_skills))
        missing_skills = list(set(jd_skills) - set(resume_skills))

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🟢 Matched Skills")

            if matched_skills:
                st.success(", ".join(matched_skills))
            else:
                st.warning("No matching skills found.")

        with col2:
            st.subheader("🔴 Missing Skills")

            if missing_skills:
                st.error(", ".join(missing_skills))
            else:
                st.success("No missing skills.")