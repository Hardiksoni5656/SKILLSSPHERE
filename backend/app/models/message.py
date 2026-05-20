from sqlalchemy import Column, Integer, String, Text

from app.database.db import Base

class Message(Base):

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    sender = Column(String, nullable=False)

    receiver = Column(String, nullable=False)

    content = Column(Text, nullable=False)