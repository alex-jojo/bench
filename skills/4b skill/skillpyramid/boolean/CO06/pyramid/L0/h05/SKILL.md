---
name: CO-co06-h05
description: |
  Delegates team assignment logic to a standardized directory and filename rule engine.
---

# CO-co06-h05: Team Assignment Logic

## Purpose  
Delegates team assignment decisions to a centralized rule engine that applies directory structure and filename conditions in prioritized order.

## When to Use  
- Paths require team assignment based on directory hierarchy (payments, tests, generated, v2, models) and filename suffix (.py).  

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/codecs/refund_codec.py`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: file path and filename | provides: team assignment logic]

## Verification  
- Tests with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).  

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.  

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
