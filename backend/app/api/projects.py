from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.deps import get_db

from app.models.project import Project

from app.schemas.project import ProjectCreate

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)

# CREATE PROJECT

@router.post("/")
def create_project(
    project: ProjectCreate,
    db: Session = Depends(get_db)
):

    new_project = Project(
        title=project.title,
        description=project.description,
        budget=project.budget,
        skills=project.skills,
        client_name=project.client_name
    )

    db.add(new_project)

    db.commit()

    db.refresh(new_project)

    return {
        "message": "Project created successfully"
    }

# GET ALL PROJECTS

@router.get("/")
def get_projects(
    db: Session = Depends(get_db)
):

    projects = db.query(Project).all()

    return projects