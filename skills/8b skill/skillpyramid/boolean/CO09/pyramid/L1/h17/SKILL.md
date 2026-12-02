---
name: CO-co09-h17
description: |
  Determines team ownership for test paths after verifying payments directory precedence via reuse
---

# SDK Test Ownership Check

## Purpose
Identifies team ownership for paths starting with `sdk/tests/` after verifying payments directory precedence using a shared atomic skill

## When to Use
- Paths beginning with `sdk/tests/` but not under `sdk/tests/payments/`

## Inputs / Expected Context
- File path string to analyze
- Reuse of payments-directory-check to verify payments directory precedence

## Workflow
1. [reuse skill: payments-directory-check | when: path evaluation | provides: payments directory verification]
2. If payments-directory-check returns a team, use that result
3. If no payments directory found, check if path begins with `sdk/tests/`
4. If true, return `@example/sdk-tooling`
5. If false, evaluate other conditions like `generated`, `v2`, or `models` directories

## Verification
- Confirm paths like `sdk/tests/unit/test.py` return `@example/sdk-tooling`
- Ensure paths like `sdk/tests/payments/custom/test.py` use payments-directory-check result
- Validate paths like `sdk/tests/generated/models/file.py` fall to other condition checks

## Constraints / Guardrails
- Must first verify payments directory via reuse before evaluating condition b
- Does not handle paths under `sdk/tests/payments/` as they are delegated to payments-directory-check
- Maintains original condition b priority for non-payments test paths

## Output
- `@example/payments` if payments directory is found
- `@example/sdk-tooling` for standard test paths
- Other teams for paths matching generated/v2/models patterns
