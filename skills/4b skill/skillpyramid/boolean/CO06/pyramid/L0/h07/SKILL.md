---
name: CO-co06-h07
description: |
  Determines team ownership for file paths using a prioritized directory and filename analysis.
---

# CO-co06-h07: Team Assignment Logic

## Purpose  
Applies directory structure and filename rules to assign file paths to specific teams using a reusable analysis skill.

## When to Use  
- Paths need team assignment based on directory hierarchy (payments, tests, generated, v2, models) and filename suffix (.py).  

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/codecs/refund_codec.py`).  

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
