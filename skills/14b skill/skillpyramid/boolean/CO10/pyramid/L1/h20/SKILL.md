---
name: CO-co10-h20
description: |
  **Skill:**
---

Delegates to shared atomic rule for payments directory detection, assigning **@example/payments** when path starts with `sdk/src/payments/` or `sdk/tests/payments/`.

# Determine Payments Team Ownership

## Purpose
Assign **@example/payments** team label when file paths start with `sdk/src/payments/` or `sdk/tests/payments/`, using a shared atomic rule for directory validation.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories to determine team ownership, specifically for paths where the immediate subdirectory is `payments`.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory]
2. If the shared rule confirms the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign **@example/payments**
3. Ignore deeper directory components (`v2`, `generated`, `models`) and file extensions (`.py`, `.ts`, etc.)

## Verification
- Confirm [reuse skill: check-immediate-payments-directory] correctly identifies paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Validate that deeper components like `v2` or `models` do not override this decision
- Ensure no other conditions (filename patterns, generated directories) are considered

## Constraints / Guardrails
- Only applies to paths directly under `sdk/src/` or `sdk/tests/`
- Does not consider nested directories or file extensions
- Takes precedence over all other team assignment rules
- Relies entirely on the shared atomic rule for validation

## Output
Team label **@example/payments** if condition is met, otherwise pass to next evaluation step
