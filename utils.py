import pdfplumber
import re
from skills import SKILLS 

def extract_text(pdf_file):
    with pdfplumber.open(pdf_file) as pdf:
        text = ""

        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text
def clean_text(text):
    text=text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s\-]", "", text)
    text=" ".join(text.split())
    return text

def extract_skills(text):
    detected_skills = []

    for skill in SKILLS:
        if skill.lower() in text.lower():
            detected_skills.append(skill)

    return detected_skills
            
def calculate_skill_match(resume_skills, jd_skills):

    resume_set = set(resume_skills)
    jd_set = set(jd_skills)

    if len(jd_set) == 0:
        return 0

    matched = resume_set & jd_set

    score = len(matched) / len(jd_set)

    return score * 100