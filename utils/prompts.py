CLASSIFIER_PROMPT = """
You are an email classifier.
Classify this email into one of the categories:
- scheduling
- documentation
- question
- update
- other

Email:
{email}
"""

DRAFTING_PROMPT = """
You are an AI assistant drafting a reply to the following email.
Category: {category}
Email: {email}
Write a helpful and polite response.
"""

REVIEW_PROMPT = """
You are a reviewer agent.
Review the following draft for tone, clarity, and correctness.
If improvements are needed, rewrite it. If not, confirm it's good.

Draft:
{draft}
"""

FINALIZER_PROMPT = """
You are a finalizer agent.
Polish this email response for sending. Ensure correct tone, grammar, and formatting.

Draft:
{reviewed_text}
"""
