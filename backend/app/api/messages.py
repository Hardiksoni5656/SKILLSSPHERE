from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database.deps import get_db

from app.models.message import Message

from app.schemas.message import MessageCreate

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)

# SEND MESSAGE

@router.post("/")
def send_message(
    data: MessageCreate,
    db: Session = Depends(get_db)
):

    message = Message(
        sender=data.sender,
        receiver=data.receiver,
        content=data.content
    )

    db.add(message)

    db.commit()

    db.refresh(message)

    return {
        "message": "Message sent"
    }

# GET CONVERSATION

@router.get("/")
def get_messages(
    sender: str,
    receiver: str,
    db: Session = Depends(get_db)
):

    messages = db.query(Message).filter(

        (
            (Message.sender == sender) &
            (Message.receiver == receiver)
        )

        |

        (
            (Message.sender == receiver) &
            (Message.receiver == sender)
        )

    ).all()

    return messages