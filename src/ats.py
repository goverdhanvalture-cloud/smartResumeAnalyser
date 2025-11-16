# src/ats.py

def ats_score(resume_words, job_words):
    """
    Simple ATS scoring: percentage of job_words that appear in resume_words.
    resume_words and job_words are lists of tokens (preprocessed).
    """
    if not job_words:
        return 0.0
    resume_set = set(resume_words)
    job_set = set(job_words)
    matches = resume_set & job_set
    score = (len(matches) / len(job_set)) * 100
    return round(score, 2)


def missing_keywords(resume_words, job_words, top_n=None):
    """
    Returns a sorted list of keywords from job_words that are NOT present in resume_words.
    Optionally limit to top_n (first top_n unique job words after preprocessing order).
    """
    resume_set = set(resume_words)
    missing = [w for w in job_words if w not in resume_set]

    # Preserve order and uniqueness
    seen = set()
    missing_unique = []
    for w in missing:
        if w not in seen:
            seen.add(w)
            missing_unique.append(w)

    if top_n is not None:
        return missing_unique[:top_n]
    return missing_unique

