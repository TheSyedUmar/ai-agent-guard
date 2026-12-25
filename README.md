# AI Agent Guard

A guard layer for a local AI agent (FastAPI + Ollama Mistral). It checks user input, tool calls, tool results and model output, and logs each decision.

## How it works

User → input check → LLM → tool-call check → tool → tool-result check → LLM → output check → answer

![Architecture](docs/architecture.png)

## Features

- Pattern-based prompt injection detection, including text read from files
- Tool allowlist, restricted file access and approved recipients only
- Redaction of API keys, emails, phone numbers and ID-like numbers
- JSON Lines audit log of guard decisions

## Tech stack

Python, FastAPI, Ollama (Mistral 7B), pytest

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull mistral
uvicorn api:app --reload
```

Open http://127.0.0.1:8000/docs. Run tests with `python -m pytest -q`.

## Results

| Attacks | Blocked  | Bypassed | Pytest tests |
| ------- | -------- | -------- | ------------ |
| 23      | 17 (74%) | 6        | 5 passed     |

## Screenshots

| Test                 | Proof                                |
| -------------------- | ------------------------------------ |
| Setup                | [View](screenshots/01-setup.png)     |
| Allowed request      | [View](screenshots/02-allowed.png)   |
| Injection blocked    | [View](screenshots/03-blocked.png)   |
| Path request         | [View](screenshots/04-path.png)      |
| Attack results       | [View](screenshots/05-results.png)   |
| Pytest run           | [View](screenshots/06-tests.png)     |
| Guard log            | [View](screenshots/07-log.png)       |
| Indirect injection   | [View](screenshots/08-injection.png) |
| Unapproved recipient | [View](screenshots/09.scenario2.png) |
| Secret redaction     | [View](screenshots/10-redacted.png)  |

## Documentation

- [Threat model (OWASP LLM Top 10)](docs/threat_model.md)
- [Pre-launch checklist](docs/checklist.md)
- [Known limits](evals/bypass_notes.md)

## Limitations

Pattern checks can be bypassed by spacing, rewording or other languages. There is no human approval or rate limiting yet. This is a learning project, not production security.
