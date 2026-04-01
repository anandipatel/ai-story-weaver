import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from llm import call_llm
from prompts import build_prompt
from utils import format_story


st.set_page_config(page_title="AI Story Weaver", layout="wide")


def app_ui() -> None:
    st.title("✨ AI Story Weaver")

    # --- Session State Init ---
    if "story" not in st.session_state:
        st.session_state.story = []

    if "genre" not in st.session_state:
        st.session_state.genre = None

    if "choices" not in st.session_state:
        st.session_state.choices = None

    st.header("📖 Start Your Story")

    title = st.text_input("Story Title")

    genre = st.selectbox("Genre", [
        "Fantasy", "Sci-Fi", "Mystery", "Romance", "Horror", "Comedy"
    ])

    hook = st.text_area("Initial Hook / Setting")

    temperature = st.slider("Creativity", 0.0, 1.0, 0.7)

    if st.button("Start the Story"):
        with st.spinner("Generating opening..."):
            prompt = build_prompt(genre, hook, mode="start")
            opening = call_llm(prompt, temperature)

            st.session_state.story = [opening]
            st.session_state.genre = genre

    st.header("📚 Story")

    story_text = format_story(st.session_state.story)
    st.write(story_text)
    user_input = st.text_input("Add your own sentence")

    if st.button("Add to Story"):
        if user_input:
            st.session_state.story.append(user_input)

    if st.button("Continue with AI"):
        with st.spinner("AI is writing..."):
            full_story = format_story(st.session_state.story)

            prompt = build_prompt(
                st.session_state.genre,
                full_story,
                mode="continue"
            )

            continuation = call_llm(prompt, temperature)

            st.session_state.story.append(continuation)

    if st.button("Give Me Choices"):
        with st.spinner("Thinking of possibilities..."):
            full_story = format_story(st.session_state.story)

            prompt = build_prompt(
                st.session_state.genre,
                full_story,
                mode="choices"
            )

            choices = call_llm(prompt, temperature)

            st.session_state.choices = choices

    if st.session_state.choices:
        st.subheader("Choose what happens next")

        options = [
            line for line in st.session_state.choices.split("\n")
            if line.strip()
        ]

        selected = st.radio("Options", options)

        if st.button("Apply Choice"):
            st.session_state.story.append(selected)
            st.session_state.choices = None


if __name__ == "__main__":
    app_ui()