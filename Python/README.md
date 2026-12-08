# Python Examples

This is a collection of example Python scripts for accessing the U-M GPT Toolkit API.

## Setup

### 1. Install dependencies

**With [uv](https://docs.astral.sh/uv/) (recommended):** uv creates the virtual environment and installs everything in one step.

```
uv sync
```

Then run any example with `uv run`, e.g. `uv run python-responses.py`.

**With pip:** create and activate a virtual environment, then install from `requirements.txt`.

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Then run any example with `python`, e.g. `python python-responses.py`.

### 2. Add your credentials

Copy `.env.example` to `.env` and fill in your credentials:

```
cp .env.example .env
```

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | The **API Key** from your toolkit key page |
| `OPENAI_API_BASE` | The **Gateway Base URL** from the same page |
| `MODEL` | Model to use for text examples |
| `IMAGE_MODEL` | Model to use for image generation (`python-image.py`) |
| `EMBEDDING_MODEL` | Model to use for embeddings (`python-embeddings.py`) |
| `REASONING_MODEL` | Model to use for reasoning (`python-reasoning.py`) |
| `DECISIONS_MODEL` | Model to use for the Decisions API (`python-decisions.py`); currently only `gpt-6-luna` |

Run `get_models.py` to see all available model names. It asks the gateway's `/models` endpoint, so the list is always current.

## Examples

| Script | Description |
|--------|-------------|
| `python-responses.py` | Basic request using the Responses API (recommended) |
| `python-chat.py` | Basic request using the Chat Completions API |
| `python_json.py` | JSON object output mode |
| `python-structured.py` | Structured output enforced with a Pydantic JSON Schema |
| `python-vision.py` | Analyze an image via URL or a base64-encoded local file |
| `python-langchain.py` | Use the gateway through the LangChain framework |
| `python-ner.py` | Named Entity Recognition (NER) using few-shot prompting |
| `python-image.py` | Generate an image saved as a PNG |
| `python-embeddings.py` | Generate text embeddings and learn what they can be used for |
| `python-reasoning.py` | Reasoning model using the `reasoning.effort` parameter |
| `python-document.py` | Analyze a PDF via URL or a base64-encoded local file |
| `python-websearch.py` | Let the model search the web with the `web_search_preview` tool |
| `python-decisions.py` | Get typed yes/no, category, and rating answers with the Decisions API |
| `get_models.py` | List all available models grouped by provider |

## For maintainers

Dependencies are declared in `pyproject.toml` and pinned in `uv.lock`. After changing them, regenerate the lockfile and `requirements.txt` so pip users stay in sync:

```
uv lock
uv export --no-hashes --no-dev --format requirements-txt -o requirements.txt
```

Run `uv run ruff check .` to lint the examples.
