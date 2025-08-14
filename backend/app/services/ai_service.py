import os
from typing import Optional

USE_MOCK = os.getenv("MOCK_AI", "false").lower() == "true"

def _mock_post(profession: str, industry: str, tone: str, theme: Optional[str]) -> str:
    base = f"As a {profession} in {industry}, here's a {tone} take"
    topic = f" on {theme}" if theme else ""
    return (
        f"{base}{topic}:\n\n"
        "• Insight: Focus on measurable outcomes over feature lists.\n"
        "• Tip: Share 1 customer story weekly.\n"
        "• CTA: What strategy worked best for you recently?"
        "\n\n#growth #careers #learning"
    )

def generate_post(profession: str, industry: str, tone: str = "professional", theme: Optional[str] = None) -> str:
    if USE_MOCK:
        return _mock_post(profession, industry, tone, theme)

    # OpenAI SDK v1 style (works if openai>=1.x is installed)
    try:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        prompt = (
            f"You are a LinkedIn content strategist. Write a concise (<150 words), {tone} LinkedIn post for a "
            f"{profession} working in the {industry} industry"
            + (f" about {theme}." if theme else ".")
            + " Make it practical (1-2 insights + 1 CTA). Avoid fluff. No emojis."
        )
        resp = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=220,
        )
        return resp.choices[0].message.content.strip()
    except Exception:
        # Fallback to legacy package if user installed old SDK
        import openai  # type: ignore
        openai.api_key = os.getenv("OPENAI_API_KEY")
        completion = openai.ChatCompletion.create(
            model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
            messages=[{"role": "user", "content": prompt}],
            max_tokens=220,
            temperature=0.7,
        )
        return completion.choices[0].message.content.strip()
