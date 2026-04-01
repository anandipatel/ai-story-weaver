# AI Story Weaver

Minimal instructions to build and run this workspace.

Prerequisites
- Python 3.8+ (3.11 recommended)
- pip

Setup

1. Create a virtual environment and activate it:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root with your Gemini API key (or set the env var directly):

```text
GEMINI_API_KEY=sk-...
```

Notes
- The code uses `google-generativeai` (Gemini). `llm.py` configures the client using `GEMINI_API_KEY` from environment variables.
- The Streamlit app entrypoint is `app.py`.

Run

Start the Streamlit app:

```bash
streamlit run app.py
```

This will open a browser with the simple UI where you can choose a mode, paste or type the "story so far", and generate continuations.

Troubleshooting
- If you see authentication errors, confirm `GEMINI_API_KEY` is set and valid.
- If `google-generativeai` fails to import, ensure you installed the packages into the active virtualenv.

Next steps (optional)
- Improve `prompts.py` to centralize prompt templates and validation.
- Add error handling and nicer UI state for long-running requests.

Scripts
-------
Three small helper scripts are included under `scripts/` to start/stop/restart the Streamlit server:

Start Streamlit (background):

```bash
scripts/start_streamlit.sh
```

Stop Streamlit:

```bash
scripts/stop_streamlit.sh
```

Restart Streamlit:

```bash
scripts/restart_streamlit.sh
```

The scripts write a PID file at `.streamlit_pid` and log output to `streamlit.log`.
