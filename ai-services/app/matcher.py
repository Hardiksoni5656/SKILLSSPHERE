from sentence_transformers import SentenceTransformer

from sklearn.metrics.pairwise import cosine_similarity

from transformers import pipeline

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def calculate_match_score(
    freelancer_skills: str,
    project_skills: str
):

    embeddings = model.encode([
        freelancer_skills,
        project_skills
    ])

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    score = round(float(similarity) * 100, 2)

    return score

def generate_proposal(
    project_title: str,
    project_description: str,
    freelancer_skills: str
):

    return f"""
Hello,

I am excited to apply for your project: "{project_title}".

I have strong experience with {freelancer_skills} and I understand your requirement for:

"{project_description}"

I can build a scalable, clean, and high-performance solution according to your expectations.

Why choose me:
- Strong full-stack development skills
- Experience with AI-powered applications
- Clean and scalable architecture
- Fast communication and timely delivery

I would love to discuss the project further.

Best Regards,
SKILLSSPHERE Freelancer
""".strip()