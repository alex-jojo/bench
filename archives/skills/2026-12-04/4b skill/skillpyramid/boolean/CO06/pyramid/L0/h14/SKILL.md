---
name: CO-co06-h14
description: |
  Applies directory and filename rules to assign file paths to specific teams using a shared logic skill.
---

# CO-co06-h14: Team Assignment for Payments Module

## Purpose  
Applies directory and filename rules to assign file paths to specific teams using a shared logic skill.

## When to Use  
- Paths under `sdk/src/payments/` or `sdk/tests/payments/`  
- Paths requiring team assignment based on directory structure and filename suffix

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/custom/models/refund.py`)

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: file path under sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment based on directory structure and filename rules]

## Verification  
- Confirm team assignment matches expected labels via feedback.  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).

## Constraints / Guardrails  
- Reuse reference follows strict condition order: a → b → c → d → e → f.  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`
