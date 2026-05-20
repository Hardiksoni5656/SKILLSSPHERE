from pydantic import BaseModel

class ProjectCreate(BaseModel):

    title: str

    description: str

    budget: str

    skills: str

    client_name: str