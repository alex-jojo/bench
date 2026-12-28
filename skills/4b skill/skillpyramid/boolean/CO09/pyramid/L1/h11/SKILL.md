---
name: CO-co09-h11
description: |
  Use the path-based-team-assignment skill to determine team ownership for test files
---

# CO-co09-h11: Test File Team Assignment

## Purpose
Delegates path-based team assignment to a reusable capability for test files

## When to Use
- When determining team ownership for test files
- For file paths in SDK test directories
- When evaluating directory structure for test files

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/orders/v1/custom/models/dispatch.test.ts")

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with sdk/tests/ | provides: determine team ownership]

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
