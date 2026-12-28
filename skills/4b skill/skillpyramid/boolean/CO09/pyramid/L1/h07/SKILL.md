---
name: CO-co09-h07
description: |
  Skill Induction: Delegates path-based team assignment to shared atomic capability
---

# Path-Based Team Assignment Delegate

## Purpose
Delegates team assignment logic to a shared atomic skill for consistent path evaluation

## When to Use
- When assigning team ownership based on file path structure
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts")

## Workflow
[reuse skill: path-based-team-assignment | when: evaluate file path against conditions | provides: determine team ownership based on path structure]

## Verification
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)
- Ensure reuse reference correctly delegates to shared capability

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
