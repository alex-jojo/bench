---
name: CO-co05-h07
description: |
  Delegates path-based team assignment to the canonical skill for consistent and prioritized directory structure evaluation
---

# CO-co05-h07: Path-Based Team Assignment

## Purpose
Delegates team ownership determination to a standardized skill that evaluates file paths according to prioritized directory structure rules.

## When to Use
- When determining team ownership for file paths in SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v1/generated/models/refund.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: file path structure contains "v2", "generated", "models", or "payments" directories | provides: team assignment based on prioritized conditions]

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions only affect condition f (not team assignment)

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only influence condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
