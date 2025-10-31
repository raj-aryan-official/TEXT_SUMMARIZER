from __future__ import annotations

import os
from typing import Optional

import gradio as gr
from transformers import pipeline


_summarizer = None


def get_summarizer():
	global _summarizer
	if _summarizer is None:
		model_name = os.environ.get("SUMMARIZER_MODEL", "facebook/bart-large-cnn")
		_summarizer = pipeline("summarization", model=model_name)
	return _summarizer


def summarize_text(text: Optional[str]) -> str:
	text = (text or "").strip()
	if not text:
		return "Error: Please paste some text to summarize."
	# Generate summary without fixed max/min length
	summarizer = get_summarizer()
	result = summarizer(text, do_sample=False)
	return result[0]["summary_text"]


def build_app() -> gr.Blocks:
	title = "🧠 AI Text Summarizer"
	description = (
		"Paste a long paragraph and generate a concise summary using the BART model "
		"(runs locally via Transformers)."
	)

	with gr.Blocks(title=title) as demo:
		gr.Markdown(f"# {title}")
		gr.Markdown(description)

		input_box = gr.Textbox(
			label="Input Text",
			placeholder="Paste or type your text here...",
			lines=12,
		)
		btn = gr.Button("Summarize")
		output_box = gr.Textbox(label="Summary", lines=8)

		btn.click(fn=summarize_text, inputs=input_box, outputs=output_box)

		return demo


if __name__ == "__main__":
	app = build_app()
	# Disable share by default for local use
	app.launch()


