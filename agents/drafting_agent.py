from openai import OpenAI
from utils.prompts import DRAFTING_PROMPT

client = OpenAI()

def draft_reply(email: str, category: str) -> str:
    prompt = DRAFTING_PROMPT.format(email=email, category=category)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"].strip()
