"""High-level summarization wrappers using send_prompt."""
from ..llm_client import send_prompt
import json

def summarize_text(text, prompt_template=None):
    prompt = prompt_template or f"Extract a concise summary from the following text:\n\n{text}\n\nOutput JSON: { {'summary':'', 'key_points':[]} }"
    resp = send_prompt(prompt)
    return resp
