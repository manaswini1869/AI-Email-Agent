from openai import OpenAI
from utils.prompts import FINALIZER_PROMPT

client = OpenAI()

def finalize_reply(reviewed_text: str) -> str:
    prompt = FINALIZER_PROMPT.format(reviewed_text=reviewed_text)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"].strip()
