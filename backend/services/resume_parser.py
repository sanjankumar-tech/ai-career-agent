
import re

SKILLS_LIST = [
    "Python", "Java", "C", "C++", "JavaScript",
    "HTML", "CSS", "React", "FastAPI", "Django",
    "Flask", "Node.js", "SQL", "PostgreSQL",
    "MySQL", "MongoDB", "Git", "GitHub",
    "Machine Learning", "Deep Learning",
    "Artificial Intelligence", "AWS", "Docker"
]


def extract_email(text):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    match = re.search(pattern, text)
    return match.group(0) if match else None


def extract_phone(text):
    pattern = r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"
    match = re.search(pattern, text)
    return match.group(0) if match else None


def extract_skills(text):
    found_skills = []

    for skill in SKILLS_LIST:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def extract_education(text):
    education_keywords = [
        "B.E.", "BE", "B.Tech", "BTech",
        "M.Tech", "MTech", "BCA", "MCA",
        "MBA", "B.Sc", "M.Sc", "Diploma",
        "Bachelor", "Master", "SSLC", "PUC"
    ]

    education_lines = []

    for line in text.splitlines():
        line = line.strip()

        if any(
            keyword.lower() in line.lower()
            for keyword in education_keywords
        ):
            education_lines.append(line)

    return education_lines


def extract_experience(text):
    patterns = [
        r"(\d+(?:\.\d+)?)\+?\s+years?\s+of\s+experience",
        r"(\d+(?:\.\d+)?)\+?\s+years?\s+experience"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return float(match.group(1))

    return 0


def parse_resume(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    return {
        "name": lines[0] if lines else None,
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience_years": extract_experience(text)
    }
