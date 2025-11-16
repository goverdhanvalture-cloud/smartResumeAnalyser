# src/main.py
import os
import csv
from read_texts import read_jobs
from preprocess import preprocess_text
from ats import ats_score
from tone import tone_analysis

# Optional: PDF support
from PyPDF2 import PdfReader

def read_resumes(folder_path):
    resumes = {}
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)
        text = ""
        if file_name.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
        elif file_name.endswith(".pdf"):
            reader = PdfReader(file_path)
            for page in reader.pages:
                text += page.extract_text() + " "
        resumes[file_name] = text
    return resumes

# 1️⃣ Load resumes and jobs
resumes = read_resumes("../data/resumes")
jobs = read_jobs("../data/jobs")

# 2️⃣ Interactive Resume Selection
resume_names = list(resumes.keys())
print("Available Resumes:")
for i, r_name in enumerate(resume_names, 1):
    print(f"{i}. {r_name}")

resume_choice = int(input("\nSelect your resume by number: "))
selected_resume_name = resume_names[resume_choice - 1]
selected_resume_text = resumes[selected_resume_name]

# 3️⃣ Interactive Job Selection
job_names = list(jobs.keys())
print("\nAvailable Jobs:")
for i, j_name in enumerate(job_names, 1):
    print(f"{i}. {j_name}")

job_choice = int(input("\nSelect a job by number: "))
selected_job_name = job_names[job_choice - 1]
selected_job_text = jobs[selected_job_name]

# 4️⃣ Preprocess Texts
resume_words = preprocess_text(selected_resume_text)
job_words = preprocess_text(selected_job_text)

# 5️⃣ Calculate ATS Score and Tone
score = ats_score(resume_words, job_words)
tone = tone_analysis(selected_resume_text)

# 6️⃣ Display Results with simple bar chart
score_bar = "#" * int(score // 5)  # Each # = 5%
print("\n=== Results ===")
print(f"Resume: {selected_resume_name}")
print(f"Job: {selected_job_name}")
print(f"ATS Score: {score}% | {score_bar}")
print(f"Tone: {tone}")

# 7️⃣ Save results to CSV
os.makedirs("../results", exist_ok=True)
csv_file = "../results/results.csv"

# Save only this session’s result
with open(csv_file, "w", newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=["resume", "job", "ATS_Score", "Tone"])
    writer.writeheader()
    writer.writerow({
        "resume": selected_resume_name,
        "job": selected_job_name,
        "ATS_Score": score,
        "Tone": tone
    })

print(f"\n✅ Results exported to {csv_file}")




