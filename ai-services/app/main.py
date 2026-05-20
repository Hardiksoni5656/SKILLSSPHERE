from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.schemas import (
    MatchRequest,
    ProposalRequest
)

from app.matcher import (
    calculate_match_score,
    generate_proposal
)

app = FastAPI(
    title="SKILLSSPHERE AI"
)

# ENABLE CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():

    return {
        "message": "AI Service Running"
    }

@app.post("/match")
def match_skills(
    data: MatchRequest
):

    score = calculate_match_score(
        data.freelancer_skills,
        data.project_skills
    )

    return {
        "match_score": score
    }

@app.post("/generate-proposal")
def generate_ai_proposal(
    data: ProposalRequest
):

    proposal = generate_proposal(
        data.project_title,
        data.project_description,
        data.freelancer_skills
    )

    return {
        "proposal": proposal
    }

@app.post("/assistant")
def ai_assistant(
    data: dict
):

    message = data.get(
        "message",
        ""
    ).lower()

    # GREETING

    if (
        "hello" in message or
        "hi" in message or
        "hey" in message
    ):

        return {
            "response":
            "Hello 👋 I am your AI freelance assistant. I can help with projects, pricing, skills, proposals, and career guidance."
        }

    # PROJECT SUGGESTIONS

    elif (
        "project" in message or
        "suggest" in message or
        "recommend" in message
    ):

        return {
            "response":
            "Based on current trends, AI SaaS platforms, chat applications, automation tools, and dashboard systems are excellent freelance project opportunities."
        }

    # PROPOSAL HELP

    elif "proposal" in message:

        return {
            "response":
            "You should highlight your skills, project understanding, delivery timeline, and communication abilities in your proposal."
        }

    # BUDGET HELP

    elif (
        "budget" in message or
        "price" in message or
        "pricing" in message
    ):

        return {
            "response":
            "For full-stack AI projects, freelancers are currently charging between $30-$60 per hour depending on complexity."
        }

    # SKILLS

    elif (
        "skills" in message or
        "learn" in message
    ):

        return {
            "response":
            "React, Next.js, FastAPI, AI integration, and cloud deployment are currently high-demand freelance skills."
        }

    # CLIENT COMMUNICATION

    elif (
        "client" in message or
        "communication" in message
    ):

        return {
            "response":
            "Always maintain professional communication, provide regular updates, and clearly define project expectations with clients."
        }

    # FALLBACK

    else:

        return {
            "response":
            "I can help with project ideas, proposals, pricing, skills, AI recommendations, and freelance guidance."
        }