from openai import OpenAI
from utils.prompts import REVIEW_PROMPT

client = OpenAI()

def review_draft(draft: str) -> str:
    prompt = REVIEW_PROMPT.format(draft=draft)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"].strip()
