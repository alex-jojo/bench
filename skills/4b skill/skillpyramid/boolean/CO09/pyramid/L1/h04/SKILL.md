---
name: CO-co09-h04
description: |
  Delegates path-based team assignment to reusable skill for consistent ownership determination
---

# CO-co09-h04: File Path Team Assignment

## Purpose
Delegates team ownership determination to a shared skill that evaluates file paths against structured conditions.

## When to Use
- When assigning team ownership based on file path structure
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts")

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with "sdk/src/payments/" or "sdk/tests/payments/" | provides: team ownership determination]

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
