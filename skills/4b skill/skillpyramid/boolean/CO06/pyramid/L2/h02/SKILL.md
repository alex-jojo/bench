---
name: CO-co06-h02
description: |
  Determines team ownership for file paths using directory structure and filename rules.
---

# CO-co06-h02: File Path Team Assignment

## Purpose  
Delegates team assignment based on directory structure and filename suffix using prioritized conditions.

## When to Use  
- Paths need team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).  

## Inputs / Expected Context  
- File path (e.g., `sdk/src/orders/v2/generated/codecs/dispatch_codec.py`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: file path is provided | provides: team assignment]

## Verification  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).  

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.  

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
