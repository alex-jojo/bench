---
name: check-immediate-payments-directory
description: |
  Determine team ownership based on immediate payments directory in SDK paths
---

# Check Immediate Payments Directory

## Purpose
Identify if a file path starts with `sdk/src/payments/` or `sdk/tests/payments/` to assign ownership to **@example/payments**, overriding all other conditions.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories to determine team ownership.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
[reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: immediate payments directory check]
1. Split the file path on `/` to identify directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
3. If true, assign **@example/payments** immediately
4. Ignore deeper directory components (`v2`, `generated`, `models`) and file extensions (`.py`, `.ts`, etc.)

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
