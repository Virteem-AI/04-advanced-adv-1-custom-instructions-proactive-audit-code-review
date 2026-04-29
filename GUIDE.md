# Exercise Guide - ADV-1

## Goal

Create project-level Copilot instructions, reusable audit prompts, a proactive audit report and a review comparison.

## Phase 1 - Ideation

Ask Copilot:

```text
We need coding standards for a Python/Flask project.
Propose standards covering naming, function guidelines, error handling, security requirements and testing.
```

## Phase 2 - Specification & Design

Design the following files:

- `.github/copilot-instructions.md`
- `.github/prompts/audit-security.prompt.md`
- `.github/prompts/audit-quality.prompt.md`

## Phase 3 - Implementation

Ask Copilot to create the instruction and prompt files, then run the audit against the existing code.

## Phase 4 - Verification

Test whether the instructions change Copilot's generated output quality.

## Phase 5 - Code Review

If the repository is hosted on GitHub:

1. Create a branch.
2. Make a small code change.
3. Open a pull request.
4. Request or enable Copilot Code Review.
5. Compare Copilot's comments with a human review.

## Expected Output

- Project-level Copilot instructions.
- Two reusable prompt files.
- `audit-report.md`.
- `review-comparison.md`.
