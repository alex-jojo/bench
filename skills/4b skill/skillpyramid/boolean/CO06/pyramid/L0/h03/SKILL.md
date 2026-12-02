---
name: CO-co06-h03
description: |
  Assigns file paths to teams based on directory structure and filename suffix using prioritized conditions.
---

# CO-co06-h03: Team Assignment Logic

## Purpose  
Applies directory and filename rules to determine team ownership for file paths.

## When to Use  
- Paths require team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/codecs/refund_codec.py`).

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: file path evaluated for team assignment | provides: team assignment]

## Verification  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
