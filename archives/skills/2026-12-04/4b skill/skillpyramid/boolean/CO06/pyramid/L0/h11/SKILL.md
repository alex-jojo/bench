---
name: CO-co06-h11
description: |
  Determines team ownership for file paths in the sdk/tests/ directory using a systematic directory and filename rule-based approach.
---

# CO-co06-h11: Team Assignment for Test Files

## Purpose  
Assigns file paths in the `sdk/tests/` directory to the quality team based on directory structure and filename rules.

## When to Use  
- Paths in `sdk/tests/` directory requiring team assignment.  
- Paths that do not meet `sdk/src/payments/` or `sdk/tests/payments/` criteria.  

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`).  

## Workflow  
1. [reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: path evaluation | provides: team assignment]

## Verification  
- For `sdk/tests/payments/...` paths, the skill returns `@example/quality`.  
- For `sdk/tests/...` paths not under `payments/`, the skill returns `@example/quality`.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.  

## Output  
Team assignment: `@example/quality` for `sdk/tests/` paths.
