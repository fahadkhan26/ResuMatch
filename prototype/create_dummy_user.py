from models import User, MasterResume, ResumeComponent, engine
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import sessionmaker
import time

# 2. Create a session
Session = sessionmaker(bind=engine)
session = Session()

# 3. Create Dummy User
dummy_user = User(id="user_123", email="alex@example.com", created_at=str(int(time.time())))

# 5. Add Dummy Components (Experience, Education, Skills)
dummy_components = [
    ResumeComponent(
        component_type="experience",
        content={
            "company": "TechCorp",
            "role": "Backend Engineer",
            "start_date": "2021-01",
            "end_date": "Present",
            "bullets": [
                "Built REST APIs using FastAPI serving 10k requests/day.",
                "Managed PostgreSQL database schema and queries."
            ]
        }
    ),
    ResumeComponent(
        component_type="experience",
        content={
            "company": "StartupX",
            "role": "Junior Developer",
            "start_date": "2019-06",
            "end_date": "2020-12",
            "bullets": [
                "Wrote unit tests for React frontend components.",
                "Assisted in deploying Docker containers to AWS."
            ]
        }
    ),
    ResumeComponent(
        component_type="skill",
        content={"skills": ["Python", "FastAPI", "React", "SQL", "Docker"]}
    ),
    ResumeComponent(
        component_type="education",
        content={
            "school": "State University",
            "degree": "B.S. Computer Science",
            "grad_year": "2019"
        }
    ),
    ResumeComponent(
        component_type="certification",
        content={
            "name": "AWS Certified Solutions Architect",
            "issuer": "Amazon Web Services",
            "year": "2022"
        }
    )
]

# 4. Create Dummy Master Resume
dummy_resume = MasterResume(
    user_id="user_123",
    full_name="Alex Engineer",
    profile_pic_url="https://example.com/alex.jpg",
    social_links={"linkedin": "linkedin.com/in/alex", "github": "github.com/alex"},
    professional_summary="Backend Engineer specializing in scalable APIs and Python.",
    components=dummy_components
)

# 6. Save to DB
session.add(dummy_user)
session.add(dummy_resume)
session.commit()

print("Database created and dummy user 'Alex Engineer' inserted successfully!")