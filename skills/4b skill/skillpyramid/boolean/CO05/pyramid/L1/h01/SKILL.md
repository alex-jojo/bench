---
name: CO-co05-h01
description: |
  Determines team ownership for file paths using path-based logic. Delegates to the path-based-team-assignment skill for consistent team assignment based on directory structure and filename rules.
---

# CO-co05-h01: Path-Based Team Assignment

## Purpose
Assigns file paths to teams using a standardized path-based logic system.

## When to Use
- When determining team ownership for SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v1/generated/models/refund.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: file path is provided | provides: team assignment]

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions (e.g., .py) are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
