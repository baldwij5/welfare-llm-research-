# welfare-llm-research

Starter repository for LLM-assisted document analysis and theory-building
(AANOF / AIAIF workflows) for welfare administration research.

## Structure
- `config/` - YAML configs for models, retrieval, and prompts
- `data/` - raw / processed data and embeddings
- `notebooks/` - Week-1 notebooks (playground, retrieval, document analysis, theory)
- `src/` - modular code (llm client, retrieval, analysis, utils)
- `prompts/` - curated prompt library for structured extraction & theory prompts

## Quickstart
1. Create a Python virtualenv (Python 3.10+ recommended)
   ```
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and add API keys if using Claude or other hosted models.
3. Run the notebooks in `notebooks/` or start with `src/utils/pdf_loader.py` to ingest documents.

## Notes
- This template is intentionally modular. Replace the placeholder client in `src/llm_client.py`
  with your Claude client or local model runner.
- Notebooks include minimal runnable examples and explanatory text.

## License
MIT
