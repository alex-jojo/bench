---
name: CO-co05-h14
description: |
  Determines team ownership for file paths using path-based logic with reuse of shared team assignment skill
---

# Path-Based Team Assignment for CO-co05-h14

## Purpose
Assigns file paths to teams based on directory structure using a shared team assignment skill

## When to Use
- When determining team ownership for file paths in SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v1/custom/models/refund.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
1. [reuse skill: path-based-team-assignment | when: file path analysis | provides: team assignment logic]
2. The shared skill evaluates the path against conditions a (payments directory), b (sdk/tests/), c (generated), d (v2), e (models), and default to determine the team.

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
