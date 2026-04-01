"""Prompt helpers for AI Story Weaver.

This module exports a single `build_prompt` function used by the Streamlit
app to construct prompts for the LLM.
"""

from typing import Optional


def build_prompt(genre: Optional[str], story: str, mode: str = "start", user_input: Optional[str] = None) -> str:
    """Return a prompt string for the requested mode.

    Args:
        genre: Optional genre string (for context).
        story: The story-so-far text.
        mode: One of "start", "continue", "choices", "user_continue".
        user_input: Optional user-provided addition (used for user_continue).

    Returns:
        A full prompt string suitable for passing to the LLM.
    """

    base = ""
    if genre:
        base += f"Genre: {genre}\n"
    base += f"Story so far:\n{story}\n\n"

    if mode == "start":
        return base + (
            "Write a compelling opening scene that hooks the reader immediately. "
            "Introduce key characters or a inciting incident naturally. "
            "Keep it vivid and show (don't tell)."
        )

    if mode == "continue":
        return base + (
            "Continue the story naturally with 1–2 paragraphs. "
            "Advance the plot and deepen character or tension."
        )

    if mode == "choices":
        return base + (
            "Provide exactly 3 distinct possible next directions for the story.\n\n"
            "Format:\n1. ...\n2. ...\n3. ...\n\n"
            "Keep each option concise (1–2 sentences) and clearly different from the others."
        )

    if mode == "user_continue":
        extra = user_input or ""
        return base + (
            f"The user added this to the story:\n{extra}\n\n"
            "Continue the story naturally incorporating this input."
        )

    # Fallback
    return base