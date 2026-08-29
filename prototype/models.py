# pyrefly: ignore [missing-import]
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Text, JSON, TypeDecorator
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import sessionmaker, declarative_base, relationship


Base = declarative_base()

# Using SQLite for the prototype
engine = create_engine('sqlite:///demo.db', connect_args={"check_same_thread": False})


class User(Base):
    __tablename__ = 'users'
    id = Column(String, primary_key=True)
    email = Column(String, unique=True)
    created_at = Column(String) # Keeping it simple as string for prototype

    master_resumes = relationship("MasterResume", uselist=False, back_populates="user")

class MasterResume(Base):
    __tablename__ = 'master_resumes'
    id = Column(Integer, primary_key=True)
    user_id = Column(String, ForeignKey('users.id'))
    full_name = Column(String)
    profile_pic_url = Column(String, nullable=True)
    social_links = Column(JSON) # e.g., {"linkedin": "...", "github": "..."}
    professional_summary = Column(Text)
    
    user = relationship("User", back_populates="master_resumes")
    components = relationship("ResumeComponent", back_populates="resume")

class ResumeComponent(Base):
    __tablename__ = 'resume_components'
    id = Column(Integer, primary_key=True)
    resume_id = Column(Integer, ForeignKey('master_resumes.id'))
    component_type = Column(String) # 'experience', 'education', 'skill', 'project'
    content = Column(JSON) # Holds the specific details
    
    resume = relationship("MasterResume", back_populates="components")


Base.metadata.create_all(engine)