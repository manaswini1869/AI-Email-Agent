from openai import OpenAI
from utils.prompts import CLASSIFIER_PROMPT

client = OpenAI()

def classify_email(email: str) -> str:
    prompt = CLASSIFIER_PROMPT.format(email=email)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"].strip().lower()
