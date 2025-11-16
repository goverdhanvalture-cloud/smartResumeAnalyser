# src/read_texts.py
import os
from pathlib import Path

try:
    # PyPDF2 optional import; if not installed, PDF reading will be skipped
    from PyPDF2 import PdfReader
except Exception:
    PdfReader = None

BASE_DIR = Path(__file__).resolve().parent.parent  # project root (smartResumeAnalyser)

def read_resumes(folder_path=None):
    """
    Read resumes from folder_path (if provided) or from project/data/resumes.
    Supports .txt and .pdf (if PyPDF2 installed).
    Returns dict: {filename: text}
    """
    if folder_path is None:
        folder = BASE_DIR / "data" / "resumes"
    else:
        folder = Path(folder_path)
    resumes = {}
    if not folder.exists():
        return resumes
    for file_name in os.listdir(folder):
        file_path = folder / file_name
        text = ""
        if file_name.lower().endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
        elif file_name.lower().endswith(".pdf") and PdfReader is not None:
            reader = PdfReader(str(file_path))
            for page in reader.pages:
                text += (page.extract_text() or "") + " "
        resumes[file_name] = text
    return resumes

def read_jobs(folder_path=None):
    """
    Read job description .txt files from folder_path or project/data/jobs.
    Returns dict: {filename: text}
    """
    if folder_path is None:
        folder = BASE_DIR / "data" / "jobs"
    else:
        folder = Path(folder_path)
    jobs = {}
    if not folder.exists():
        return jobs
    for file_name in os.listdir(folder):
        if file_name.lower().endswith(".txt"):
            file_path = folder / file_name
            with open(file_path, "r", encoding="utf-8") as f:
                jobs[file_name] = f.read()
    return jobs



