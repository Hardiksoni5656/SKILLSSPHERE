from sqlalchemy import Column, Integer, String, Text

from app.database.db import Base

class Bid(Base):

    __tablename__ = "bids"

    id = Column(Integer, primary_key=True, index=True)

    project_id = Column(Integer, nullable=False)

    freelancer_name = Column(String, nullable=False)

    proposal = Column(Text, nullable=False)

    bid_amount = Column(String, nullable=False)