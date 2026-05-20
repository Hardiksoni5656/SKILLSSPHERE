from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.db import Base, engine

# IMPORT MODELS
from app.models.user import User
from app.models.project import Project
from app.models.bid import Bid
# IMPORT ROUTES
from app.api.auth import router as auth_router
from app.api.projects import router as project_router
from app.api.bids import router as bid_router
from app.api.messages import router as message_router
from app.models.message import Message
from app.api.upload import router as upload_router


# CREATE DATABASE TABLES
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SKILLSSPHERE API",
    version="1.0.0"
)

# CORS CONFIGURATION
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# REGISTER ROUTES
app.include_router(auth_router)
app.include_router(project_router)
app.include_router(bid_router)
app.include_router(message_router)
app.include_router(upload_router)
# ROOT ROUTE
@app.get("/")
def root():
    return {
        "message": "SKILLSSPHERE Backend Running Successfully"
    }