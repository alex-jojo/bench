---
name: CO-co09-h16
description: |
  Assign team ownership based on file path structure using shared path evaluation logic
---

# File Path Team Assignment

## Purpose
A concrete implementation of path-based team assignment using a shared evaluation skill

## When to Use
- When determining team ownership for SDK source/test files
- For file paths in sdk/src/payments/ directory
- When following the standardized path evaluation workflow

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v2/generated/codecs/refund_codec.ts")

## Workflow
1. [reuse skill: path-based-team-assignment | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment]
2. Apply first matching condition from the shared skill's evaluation
3. Use default @example/core if no conditions are met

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
