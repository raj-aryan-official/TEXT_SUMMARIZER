# 🧠 AI Text Summarizer

A simple, beginner-friendly text summarizer built with Python, Gradio, and Hugging Face Transformers using the `facebook/bart-large-cnn` model. Runs locally (no API keys).

## Features
- Paste long text and generate a concise summary
- Clean Gradio UI (textarea input, button, summary output)
- Uses Transformers pipeline under the hood
- Fixed summary length limits: `max_length=60`, `min_length=20`
- Basic error handling for empty inputs

## Setup and Run
1. Open a terminal in Cursor.
2. Navigate to the project folder:
   ```bash
   cd text_summarizer
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python main.py
   ```
5. A local Gradio link will appear in the terminal. Open it in your browser.

Notes:
- The first run will download model weights (~1.6GB).
- To choose a different summarization model, set the environment variable `SUMMARIZER_MODEL` before running, e.g. `facebook/bart-large-cnn` (default).

## Files
- `main.py` — Gradio app and summarization code
- `requirements.txt` — project dependencies
- `README.md` — this guide

## License
MIT
