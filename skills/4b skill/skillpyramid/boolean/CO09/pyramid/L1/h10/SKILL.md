---
name: CO-co09-h10
description: |
  Determine team ownership using path-based rules via reuse of path-based-team-assignment skill
---

# Path-Based Team Assignment for CO-co09-h10

## Purpose
A skill that delegates team assignment based on file path structure to a reusable capability.

## When to Use
- When assigning team ownership based on file path structure
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v1/generated/models/dispatch.py")

## Workflow
1. Split the path by '/' to identify components
2. [reuse skill: path-based-team-assignment | when: analyzing file path | provides: team ownership determination]
3. Apply the first matching condition from the reused skill's logic
4. Use default @example/core if no conditions are met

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
