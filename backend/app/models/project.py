from sqlalchemy import Column, Integer, String, Text

from app.database.db import Base

class Project(Base):

    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(Text, nullable=False)

    budget = Column(String, nullable=False)

    skills = Column(String, nullable=False)

    client_name = Column(String, nullable=False)