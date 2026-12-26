---
name: CO-co10-h01
description: |
  Skill for Future Cases with Reused Payments Check
---

# Skill for Future Cases

## Purpose
Determine team ownership for paths in `sdk/src/payments/` or `sdk/tests/payments/` by reusing a shared atomic check for immediate payments directory.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories to determine team ownership, specifically for paths that may start with `payments/`.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team label @example/payments]
2. If the reused skill returns **@example/payments**, assign ownership to **@example/payments** and stop further checks.
3. If the reused skill does not apply, proceed with other checks (not detailed here).

## Verification
- Confirm path starts with `sdk/src/payments/` or `sdk/tests/payments/` triggers the shared check.
- Validate that deeper components like `v2` or `models` do not override this decision.
- Ensure the reuse reference is correctly applied in the first step of the workflow.

## Constraints / Guardrails
- Only applies to paths directly under `sdk/src/` or `sdk/tests/`
- Does not consider nested directories or file extensions
- Takes precedence over all other team assignment rules

## Output
Team label **@example/payments** if condition is met, otherwise pass to next evaluation step
