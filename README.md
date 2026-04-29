# Starter repo - ADV-1

Intentionally simple repository with several audit findings:

- Non-compliant naming (`getTasks`, `createTask`).
- Insufficient input validation.
- Debug endpoint exposing a fake sensitive value.
- `debug=True`.
- Minimal tests.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

## To Create During the Exercise

- `.github/copilot-instructions.md`
- `.github/prompts/audit-security.prompt.md`
- `.github/prompts/audit-quality.prompt.md`
- `audit-report.md`
- `review-comparison.md`
