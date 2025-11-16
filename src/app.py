import os
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from PyPDF2 import PdfReader
from textblob import TextBlob

# ---------------------------------------
# READ RESUMES (TXT or PDF)
# ---------------------------------------
def read_resumes(folder):
    resumes = {}
    if not os.path.exists(folder):
        return resumes

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if file.endswith(".txt"):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                resumes[file] = f.read()

        elif file.endswith(".pdf"):
            try:
                reader = PdfReader(path)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() or ""
                resumes[file] = text
            except:
                pass
    return resumes


# ---------------------------------------
# READ JOB DESCRIPTIONS
# ---------------------------------------
def read_jobs(folder):
    jobs = {}
    if not os.path.exists(folder):
        return jobs

    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            jobs[file] = f.read()
    return jobs


# ---------------------------------------
# SIMPLE TONE ANALYSIS
# ---------------------------------------
def tone_analysis(text):
    blob = TextBlob(text)
    p = blob.sentiment.polarity
    if p > 0.2:
        return "Positive"
    elif p < -0.2:
        return "Negative"
    else:
        return "Neutral"


# ---------------------------------------
# ATS SCORE + MISSING SKILLS
# ---------------------------------------
SKILL_LIST = [
    "python", "java", "c", "sql", "excel", "communication",
    "teamwork", "machine learning", "data analysis",
    "leadership", "presentation", "html", "css"
]

def calculate_ats(resume_text, job_text):
    resume_words = resume_text.lower()
    job_words = job_text.lower()

    found_skills = []
    missing_skills = []

    for skill in SKILL_LIST:
        if skill in resume_words:
            found_skills.append(skill)
        else:
            if skill in job_words:
                missing_skills.append(skill)

    total = len(found_skills) + len(missing_skills)
    ats_score = int((len(found_skills) / total) * 100) if total > 0 else 0

    return ats_score, found_skills, missing_skills


# ---------------------------------------
# HEATMAP DATA (WORD MATCH)
# ---------------------------------------
def heatmap_data(resume_text, job_text):
    resume_words = set(resume_text.lower().split())
    job_words = set(job_text.lower().split())

    common = resume_words.intersection(job_words)
    only_resume = resume_words - job_words
    only_job = job_words - resume_words

    return len(common), len(only_resume), len(only_job)


# ---------------------------------------
# STREAMLIT UI
# ---------------------------------------
st.title("📄 Smart Resume Analyzer (GUI Version)")
st.write("Upload your resume and choose a job description to get an ATS Score, Tone, Missing Skills, and Heatmap Visualization.")

resume_folder = "data/resumes"
job_folder = "data/jobs"

resumes = read_resumes(resume_folder)
jobs = read_jobs(job_folder)

# Show error if empty
if len(resumes) == 0:
    st.error("❌ No resumes found in /data/resumes/")
if len(jobs) == 0:
    st.error("❌ No job descriptions found in /data/jobs/")

# Dropdowns
selected_resume = st.selectbox("📌 Select Resume", ["--select--"] + list(resumes.keys()))
selected_job = st.selectbox("📌 Select Job Description", list(jobs.keys()) if jobs else [])

# MAIN LOGIC
if selected_resume != "--select--" and selected_job:

    resume_text = resumes[selected_resume]
    job_text = jobs[selected_job]

    # --- ATS SCORE ---
    ats, found, missing = calculate_ats(resume_text, job_text)
    tone = tone_analysis(resume_text)

    st.subheader("📊 Analysis Results")
    st.write(f"**ATS Score:** {ats}%")
    st.write(f"**Tone:** {tone}")
    st.write("### ✅ Skills Found:", found)
    st.write("### ❌ Missing Skills:", missing)

    # --- HEATMAP ---
    st.subheader("📈 Resume vs Job Description Heatmap")

    c, r_only, j_only = heatmap_data(resume_text, job_text)

    data = [
        [c, r_only],
        [j_only, 0]
    ]

    plt.figure(figsize=(5, 3))
    sns.heatmap(data, annot=True, fmt="d", cmap="YlGnBu",
                xticklabels=["Common", "Only Resume"],
                yticklabels=["Only Job", "None"])
    st.pyplot(plt)






