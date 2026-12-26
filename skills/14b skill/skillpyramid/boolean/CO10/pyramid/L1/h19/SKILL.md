---
name: CO-co10-h19
description: |
  Skill for Path-to-Team Assignment after immediate payments check
---

# Path-to-Team Assignment with Immediate Payments Check

## Purpose
Assign team ownership based on file path patterns, delegating immediate `payments` directory checks to a shared atomic capability before evaluating `generated`, `v2`, or `models`.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories to determine team ownership, ensuring immediate `payments` directory checks are handled by a shared skill.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: @example/payments]
2. If the above check returns **@example/payments**, assign that team and stop further evaluation.
3. If not, check if any directory component (at any depth) contains `generated`, `v2`, or `models`.
4. If found, assign **@example/sdk-tooling**.
5. If none of the above conditions are met, proceed to other evaluation rules (not covered in this skill).

## Verification
- Confirm immediate `payments` check is executed first using the shared skill
- Validate that `generated`, `v2`, or `models` are only evaluated when immediate `payments` is not found
- Ensure no other conditions (filename patterns, nested directories) are considered in this skill

## Constraints / Guardrails
- Requires the `check-immediate-payments-directory` skill to be available
- Only applies to paths under `sdk/src/` or `sdk/tests/`
- Does not consider nested directories or file extensions in this skill
- Takes precedence over other team assignment rules only after immediate `payments` check

## Output
Team label **@example/payments** if immediate `payments` directory is found, otherwise **@example/sdk-tooling** if `generated`, `v2`, or `models` are present, or pass to next evaluation step
