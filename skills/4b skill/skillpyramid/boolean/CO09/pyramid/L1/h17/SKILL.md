---
name: CO-co09-h17
description: |
  Determine team ownership by delegating to path-based-team-assignment skill for structured file path evaluation
---

# CO-co09-h17: Team Assignment via Path Analysis

## Purpose
A concrete implementation of path-based team assignment that delegates to a shared capability for consistent file path evaluation

## When to Use
- When assigning team ownership based on file path structure
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts")

## Workflow
1. Split the path by '/' to identify components
2. [reuse skill: path-based-team-assignment | when: file path analysis | provides: team ownership determination]
3. Use the result from the shared skill to assign team ownership
4. Apply the first matching condition from the shared skill's evaluation
5. Use default @example/core if no conditions are met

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
