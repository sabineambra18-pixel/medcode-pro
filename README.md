# MedCode Pro — CPC/CCA/CCS Trainer

A Streamlit medical coding trainer for CPC, CCA, and CCS practice, covering ICD-10-CM, CPT, and HCPCS Level II.

## Features

- Built-in coding cases
- ICD-10-CM, CPT, and HCPCS practice
- Certification filters for CPC, CCA, and CCS
- Score tracking
- Optional AI case generation with Anthropic

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows PowerShell
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Community Cloud deployment

1. Push this repository to GitHub.
2. Go to Streamlit Community Cloud.
3. Create a new app from your GitHub repository.
4. Set the main file path to:

```text
app.py
```

5. Deploy.

## Optional Anthropic API key

For AI case generation, add this in Streamlit Community Cloud under app secrets:

```toml
ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

Do not commit real API keys to GitHub.

## Files

- `app.py` — main Streamlit application
- `requirements.txt` — Python dependencies
- `.gitignore` — prevents local scores/settings/secrets from being committed
- `.streamlit/config.toml` — Streamlit theme settings
- `.streamlit/secrets.toml.example` — example only; do not put real secrets in GitHub
