from pydantic import BaseModel

class BidCreate(BaseModel):

    project_id: int

    freelancer_name: str

    proposal: str

    bid_amount: str