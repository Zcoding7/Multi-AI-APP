"""Ask Groq a question, falling back to the next model if one fails."""
import os

from openai import OpenAI

GROQ_URL = "https://api.groq.com/openai/v1"
MODELS = ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"]


def generate_response(prompt, temperature: float = 0.3, max_tokens: int = 1024):
    """prompt is a string, or a list of {"role", "content"} chat messages."""
    key = os.getenv("GROQ_API_KEY")
    if not key or key == "YOUR_GROQ_API_KEY":
        return "Error: GROQ_API_KEY missing. Add it to Streamlit Secrets or set it as an environment variable."

    client = OpenAI(api_key=key, base_url=GROQ_URL)
    messages = [{"role": "user", "content": prompt}] if isinstance(prompt, str) else prompt
    last_err = None

    for model in MODELS:
        try:
            extra = {}
            if "gpt-oss" in model:
                extra["reasoning_effort"] = "low"
            elif "qwen" in model:
                extra["reasoning_effort"] = "none"
            r = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_completion_tokens=max_tokens,
                **extra,
            )
            text = r.choices[0].message.content
            if text and text.strip():
                return text
            last_err = Exception(f"{model} gave an empty answer")
        except Exception as e:
            last_err = e

    return (
        "Groq model failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1) Wait a minute and try again (you may have hit a rate limit).\n"
        "2) Pick another model from https://console.groq.com/docs/models "
        "and put it in MODELS in groq.py.\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    )
