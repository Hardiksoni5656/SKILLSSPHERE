from pydantic import BaseModel

class MatchRequest(BaseModel):

    freelancer_skills: str

    project_skills: str

class ProposalRequest(BaseModel):

    project_title: str

    project_description: str

    freelancer_skills: str