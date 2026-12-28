---
name: CO-co09-h01
description: |
  Assign team ownership based on file path structure using shared path analysis capability
---

# CO-co09-h01: File Path Team Assignment

## Purpose
Determine team ownership for file paths using a shared path analysis skill

## When to Use
- When assigning team ownership based on file path structure
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts")

## Workflow
1. [reuse skill: path-based-team-assignment | when: evaluating file path | provides: team ownership]
2. Use the returned team label for assignment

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
