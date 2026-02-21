from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

app = FastAPI()

# ✅ Allow frontend (React) to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Database setup
DATABASE_URL = "sqlite:///./db.sqlite3"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ✅ Resume table
class Resume(Base):
    __tablename__ = "resume"
    id = Column(Integer, primary_key=True, index=True)
    section = Column(String, index=True)
    content = Column(String)

# ✅ Create tables automatically
Base.metadata.create_all(bind=engine)

# ✅ Seed DB if empty
def seed_db():
    db = SessionLocal()
    if db.query(Resume).count() == 0:  # only insert if empty
        entries = [
            Resume(section="skills", content="Java, SQL, Spring Boot, HTML, CSS, JavaScript, Bootstrap"),
            Resume(section="projects", content="Student Result Management System using Spring Boot, Thymeleaf, Maven, MySQL"),
            Resume(section="education", content="B.Tech CSE at Shri Ram Institute of Technology (2022-2026), CGPA: 7.54"),
            Resume(section="internships", content="ShareBite (AI & Data Analytics Intern), TechnoHacks Solutions Pvt. Ltd (Java Development Intern)"),
            Resume(section="achievements", content="NPTEL Java Certification, Infosys Core Java, LetsUpgrade Bootcamp"),
            Resume(section="objective", content="Constantly learning, challenging myself, and performing better in line with company requirements"),
            Resume(section="yourself", content="I am Durgesh Dahayat, a Backend Developer and Java & Spring Boot Enthusiast."),
            Resume(section="contact", content="Phone: 7067403716 | Email: durgehdahayat1@gmail.com | LinkedIn: https://www.linkedin.com/in/durgesh-dahayat-b527a7267/")
        ]
        db.add_all(entries)
        db.commit()
    db.close()

seed_db()  # run seeding once at startup

# ✅ Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Backend running"}

# ✅ Resume Chat Endpoint
@app.get("/chat")
def chat(query: str, db: Session = Depends(get_db)):
    q = query.lower().strip()

    result = db.query(Resume).filter(Resume.section == q).first()
    if result:
        return {"answer": f"My {q} are: {result.content}"}

    # Fallback hardcoded answers
    if "skill" in q:
        return {"answer": "My technical skills include Java, SQL, Spring Boot, HTML, CSS, JavaScript, and more."}
    elif "project" in q:
        return {"answer": "I built a Student Result Management System using Spring Boot, Thymeleaf, Maven, and MySQL."}
    elif "education" in q:
        return {"answer": "I am pursuing B.Tech CSE at Shri Ram Institute of Technology (2022-2026), CGPA: 7.54."}
    elif "internship" in q:
        return {"answer": "I interned at ShareBite (AI & Data Analytics) and TechnoHacks Solutions Pvt. Ltd (Java Development)."}
    elif "achievement" in q:
        return {"answer": "Certified in Java (NPTEL, Infosys Springboard), completed LetsUpgrade Bootcamp."}
    elif "objective" in q:
        return {"answer": "My objective is to constantly learn, challenge myself, and perform better in line with company requirements."}
    elif "yourself" in q or "about you" in q:
        return {"answer": "I am Durgesh Dahayat, a Backend Developer and Java & Spring Boot Enthusiast. I am pursuing B.Tech CSE at Shri Ram Institute of Technology (2022-2026). I have experience with FastAPI, SQLAlchemy, React, and building resume-driven portfolio projects."}
    elif "contact" in q or "phone" in q:
        return {"answer": "You can reach me at Mo.7067403716"}
    elif "email" in q:
        return {"answer": "My email is durgehdahayat1@gmail.com"}
    elif "linkedin" in q:
        return {"answer": "Here is my LinkedIn: https://www.linkedin.com/in/durgesh-dahayat-b527a7267/"}
    elif "contact info" in q or "details" in q:
        return {"answer": "Phone: 7067403716 | Email: durgehdahayat1@gmail.com | LinkedIn: https://www.linkedin.com/in/durgesh-dahayat-b527a7267/"}
    else:
        return {"answer": f"You asked: {query}. Please check my resume for details."}

# ✅ Resume Download Endpoint
@app.get("/download_resume")
def download_resume():
    return FileResponse("resume.pdf", media_type="application/pdf", filename="Durgesh_Resume.pdf")