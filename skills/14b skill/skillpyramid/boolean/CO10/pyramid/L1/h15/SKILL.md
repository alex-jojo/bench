---
name: CO-co10-h15
description: |
  Determine team ownership for SDK Python files using immediate payments directory check
---

# Check SDK Python File Ownership

## Purpose
Identify if a Python file in the SDK directory tree belongs to **@example/payments** by verifying the immediate directory structure through a shared atomic check.

## When to Use
Use when evaluating Python files in `sdk/src/` or `sdk/tests/` directories for team ownership assignment.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. Split the file path on `/` to identify directory components
2. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/ or sdk/tests/ | provides: immediate payments directory verification]
3. If the shared skill confirms the immediate payments directory, assign **@example/payments**
4. Otherwise, no team assignment is made for this file

## Verification
- Confirm the reuse reference to `check-immediate-payments-directory` is properly implemented
- Validate that only paths starting with `sdk/src/payments/` or `sdk/tests/payments/` trigger the @example/payments assignment
- Ensure file extensions (e.g., `.py`) no longer influence the decision

## Constraints / Guardrails
- Only applies to Python files in SDK directories
- Relies entirely on the shared immediate payments directory verification
- Does not consider nested directories or filename patterns

## Output
Team label **@example/payments** if the immediate payments directory condition is met, otherwise no assignment
