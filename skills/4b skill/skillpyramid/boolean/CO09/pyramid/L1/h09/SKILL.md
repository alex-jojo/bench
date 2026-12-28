---
name: CO-co09-h09
description: |
  Delegates team assignment logic to the path-based-team-assignment skill for file path analysis
---

# CO-co09-h09: File Path Team Assignment

## Purpose
A reusable capability to evaluate file paths against predefined conditions and delegate team assignment to the shared path-based team assignment skill.

## When to Use
- When determining team ownership based on file path structure
- For files in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v1/custom/codecs/dispatch_codec.py")

## Workflow
[reuse skill: path-based-team-assignment | when: file path structure | provides: team ownership determination]

## Verification
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)
- Ensure directory structure takes precedence over file type

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
