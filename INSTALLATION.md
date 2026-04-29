# Installation - ADV-1

## Prerequisites

- Python 3.11+.
- GitHub Copilot Chat or Agent Mode.
- A GitHub repository if you want to test Copilot Code Review end to end.
- Basic knowledge of code standards and security review.

## Setup

From the `repo/` folder:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

## Verification

The starter tests should pass before the audit. The purpose of the exercise is to identify quality and security issues beyond the existing tests.
