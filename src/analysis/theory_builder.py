"""Helpers to convert extracted mechanisms into formal propositions."""
from ..llm_client import send_prompt

def build_framework(mechanisms_json):
    prompt = f"Given these mechanisms: {mechanisms_json}\nWrite a concise theoretical framework, propositions, and hypotheses."
    return send_prompt(prompt)
