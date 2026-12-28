---
name: path-based-team-assignment
description: |
  Determine team ownership based on file path structure and condition evaluation
---

# Path-Based Team Assignment

## Purpose
A reusable capability to evaluate file paths against predefined conditions to determine the correct team ownership.

## When to Use
- When assigning team ownership based on file path structure
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts")

## Workflow
1. Split the path by '/' to identify components
2. [reuse skill: path-based-team-assignment | when: evaluating file path structure | provides: team ownership determination]
3. Apply the result from the shared operation

## Verification
- Test paths against all condition combinations
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
