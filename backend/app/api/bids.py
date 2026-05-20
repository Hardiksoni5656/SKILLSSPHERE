from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.deps import get_db

from app.models.bid import Bid

from app.schemas.bid import BidCreate

router = APIRouter(
    prefix="/bids",
    tags=["Bids"]
)

# CREATE BID

@router.post("/")
def create_bid(
    bid: BidCreate,
    db: Session = Depends(get_db)
):

    new_bid = Bid(
        project_id=bid.project_id,
        freelancer_name=bid.freelancer_name,
        proposal=bid.proposal,
        bid_amount=bid.bid_amount
    )

    db.add(new_bid)

    db.commit()

    db.refresh(new_bid)

    return {
        "message": "Bid submitted successfully"
    }

# GET PROJECT BIDS

@router.get("/{project_id}")
def get_project_bids(
    project_id: int,
    db: Session = Depends(get_db)
):

    bids = db.query(Bid).filter(
        Bid.project_id == project_id
    ).all()

    return bids