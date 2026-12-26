---
name: CO-co10-h08
description: |
  Use immediate payments directory check to assign @example/payments ownership
---

# Assign Payments Team via Immediate Directory Check

## Purpose
Delegate team ownership determination to the `check-immediate-payments-directory` skill when evaluating file paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories where the immediate subdirectory is `payments`.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: immediate payments directory check]
2. If the reuse reference returns **@example/payments**, apply this team label
3. Ignore deeper directory components (`v2`, `generated`, `models`) and file extensions (`.py`, `.ts`, etc.)

## Verification
- Confirm path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- Validate that deeper components like `v2` or `models` do not override this decision
- Ensure no other conditions (filename patterns, generated directories) are considered

## Constraints / Guardrails
- Only applies to paths directly under `sdk/src/` or `sdk/tests/`
- Does not consider nested directories or file extensions
- Takes precedence over all other team assignment rules

## Output
Team label **@example/payments** if condition is met, otherwise pass to next evaluation step
