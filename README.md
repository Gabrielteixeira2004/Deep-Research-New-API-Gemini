# Deep Research & Gemini API Demo

This project demonstrates how to use the Google GenAI SDK to interact with Gemini models, including the Deep Research agent.

## Prerequisites

- Python 3.11+
- [uv](https://github.com/astral-sh/uv) (for dependency management)
- A Google Cloud Project with Vertex AI/Gemini API enabled
- Valid credentials/API key

## Setup

This project uses `uv` for dependency management.

1.  **Install dependencies:**

    ```bash
    uv sync
    ```

2.  **Environment Variables:**

    The application expects environment variables to be loaded. Currently, `utils.py` is configured to load from a specific path. Ensure you have your API keys set up correctly (e.g., `GOOGLE_API_KEY`, `GCLOUD_PROJECT`, etc., depending on your specific auth method).

    If you need to change the location of your `.env` file, modify `utils.py`.

## Usage

You can run the scripts using `uv run`.

### 1. Deep Research (`deep_research.py`)

This script initiates a background research task using the `deep-research-pro-preview-12-2025` agent and polls for the result.

```bash
uv run deep_research.py
```

### 2. Standard Interaction (`normal_use.py`)

This script demonstrates a simple interaction with the `gemini-3-pro-preview` model.

```bash
uv run normal_use.py
```

## Project Structure

- `deep_research.py`: Main script for the Deep Research agent.
- `normal_use.py`: Script for standard model interactions.
- `utils.py`: Utility module for environment setup/authentication.
- `pyproject.toml`: Project configuration and dependencies.
