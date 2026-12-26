---
name: CO-co06-h09
description: |
  **Skill:** Delegates team assignment to a centralized rule engine that applies prioritized directory and filename conditions.
---

# CO-co06-h09: Team Assignment Based on Path Structure

## Purpose  
Delegates team assignment decisions to a centralized rule engine that applies prioritized directory and filename conditions.

## When to Use  
- Paths need team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: path starts with sdk/tests/ and next directory is payments | provides: team assignment based on directory structure and filename rules]

## Verification  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).  

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.  

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
