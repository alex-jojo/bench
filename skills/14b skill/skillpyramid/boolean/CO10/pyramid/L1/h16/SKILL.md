---
name: CO-co10-h16
description: |
  Determine team ownership for SDK test paths with priority to payments directory
---

# Determine Team Ownership for SDK Test Paths

## Purpose
Evaluate file paths in `sdk/tests/` directories to assign ownership, prioritizing `@example/payments` when the immediate subdirectory is `payments`.

## When to Use
Use when evaluating file paths under `sdk/tests/` to determine team ownership, especially for paths containing nested directories like `payments`, `v2`, or `models`.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: immediate payments directory check]
2. If the above skill returns **@example/payments**, use that result immediately
3. If not, check if the path starts with `sdk/tests/`
4. If true, assign **@example/quality** (this applies to paths under `sdk/tests/` but not under `payments` subdirectory)
5. If none of the above conditions apply, pass to next evaluation step

## Verification
- Confirm paths under `sdk/tests/payments/` are mapped to **@example/payments** via the shared skill
- Validate paths under `sdk/tests/` but not `payments` are mapped to **@example/quality**
- Ensure no other conditions (filename patterns, generated directories) are considered

## Constraints / Guardrails
- Only applies to paths under `sdk/tests/` or `sdk/src/`
- Delegates to `check-immediate-payments-directory` for payment directory evaluation
- `@example/quality` is only assigned for non-payments subdirectories under `sdk/tests/`

## Output
Team label **@example/payments** or **@example/quality** based on path structure, or pass to next evaluation step
