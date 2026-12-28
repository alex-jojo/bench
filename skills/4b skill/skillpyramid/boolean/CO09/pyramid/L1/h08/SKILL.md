---
name: CO-co09-h08
description: |
  Delegates path-based team assignment to reusable skill for consistent ownership determination
---

# CO-co09-h08: File Path Team Assignment

## Purpose
A concrete implementation of path-based team assignment logic using a shared reusable capability.

## When to Use
- When determining team ownership from file paths
- For SDK source/test directories
- When evaluating directory structure patterns

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts")

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path structure | provides: team ownership determination]

## Verification
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)
- Test edge cases with conflicting directory patterns

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
