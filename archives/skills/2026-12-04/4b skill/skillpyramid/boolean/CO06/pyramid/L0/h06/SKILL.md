---
name: CO-co06-h06
description: |
  [reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: analyzing file path | provides: team assignment based on directory structure and filename suffix]
---

# CO-co06-h06

## Purpose  
Determine the correct team for a file path using prioritized directory and filename rules.

## When to Use  
- Paths require team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/codecs/refund_codec.py`).

## Workflow  
1. [reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: analyzing file path | provides: team assignment based on directory structure and filename suffix]

## Verification  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
