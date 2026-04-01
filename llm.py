from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv(override=True)

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def call_llm(prompt, temperature=0.7):
    """Call the LLM.

    The model name is read from the `GROQ_MODEL` environment variable so you
    can change it without editing code. If the model is not set or has been
    decommissioned, this function returns an actionable error string.
    """
    model = os.getenv("GROQ_MODEL")
    if not model:
        return (
            "⚠️ Error: GROQ_MODEL not configured.\n"
            "Set the environment variable `c` to a supported model name.\n"
            "See: https://console.groq.com/docs/deprecations for recommended replacements."
        )

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a master storyteller."},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
        )

        return response.choices[0].message.content

    except Exception as e:
        msg = str(e)
        # Detect decommissioned-model errors and give a helpful message.
        if "model_decommissioned" in msg or "decommissioned" in msg:
            return (
                msg + "⚠️ Error: The model configured appears to be decommissioned.\n"
                "Please set `GROQ_MODEL` to a supported model name.\n"
                "See: https://console.groq.com/docs/deprecations for guidance."
            )

        return f"⚠️ Error: {msg}"