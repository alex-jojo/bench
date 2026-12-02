---
name: CO-co06-h19
description: |
  Applies directory and filename rules to assign file paths to specific teams via a reusable skill.
---

# CO-co06-h19: Team Assignment Logic

## Purpose  
Applies directory and filename rules to assign file paths to specific teams via a reusable skill.

## When to Use  
- Paths require team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).  

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: a file path is provided | provides: team assignment based on directory structure and filename suffix]

## Verification  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).  

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.  

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
