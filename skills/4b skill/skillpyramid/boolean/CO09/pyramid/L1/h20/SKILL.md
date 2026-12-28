---
name: CO-co09-h20
description: |
  Delegates path-based team assignment to reusable skill for consistent ownership determination
---

# CO-co09-h20: File Path Team Assignment

## Purpose
Delegates file path analysis to a shared capability for consistent team ownership determination

## When to Use
- When assigning team ownership based on file path structure
- For SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v2/generated/models/refund.py")

## Workflow
[reuse skill: path-based-team-assignment | when: file path starts with sdk/src/ or sdk/tests/ | provides: path-based team assignment]

## Verification
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)
- Test paths against all condition combinations

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
