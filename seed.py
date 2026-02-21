from main import SessionLocal, Resume

db = SessionLocal()

resume_entries = [
    {"section": "skills", "content": "Java, SQL, Spring Boot, React, Python"},
    {"section": "projects", "content": "Student Result Management System"},
    {"section": "education", "content": "B.Tech in Computer Science Engineering"},
    {"section": "internships", "content": "ShareBite, TechnoHacks Solutions Pvt. Ltd"},
    {"section": "achievements", "content": "NPTEL Java, Infosys Springboard"},
    {"section": "objectives", "content": "To secure a challenging position..."}
]

for entry in resume_entries:
    db.add(Resume(section=entry["section"], content=entry["content"]))

db.commit()
db.close()