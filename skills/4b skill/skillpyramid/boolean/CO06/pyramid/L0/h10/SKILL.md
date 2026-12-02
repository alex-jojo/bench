---
name: CO-co06-h10
description: |
  Determines team assignment for file paths using directory structure and filename rules through reuse of a shared capability.
---

# CO-co06-h10

## Purpose  
Delegate team assignment logic to a shared skill using directory structure and filename rules.

## When to Use  
- File paths require team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).  

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: processing a file path | provides: team assignment based on directory structure and filename suffix]

## Verification  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).  

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.  

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
