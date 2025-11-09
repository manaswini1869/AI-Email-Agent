from fastapi import FastAPI
from pydantic import BaseModel

from agents.classifier_agent import classify_email
from agents.drafting_agent import draft_reply
from agents.reviewer_agent import review_draft
from agents.finalizer_agent import finalize_reply

app = FastAPI()

class EmailRequest(BaseModel):
    email: str

@app.post("/generate-reply")
def generate_reply(req: EmailRequest):
    # Step 1: Classify
    category = classify_email(req.email)

    # Step 2: Draft
    draft = draft_reply(req.email, category)

    # Step 3: Review
    reviewed = review_draft(draft)

    # Step 4: Finalize
    final = finalize_reply(reviewed)

    return {
        "category": category,
        "draft": draft,
        "reviewed": reviewed,
        "final_reply": final
    }
