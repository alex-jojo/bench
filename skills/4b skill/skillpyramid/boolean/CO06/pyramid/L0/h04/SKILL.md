---
name: CO-co06-h04
description: |
  Uses the team-assignment-based-on-directory-structure-and-filename-suffix skill to determine team ownership for file paths starting with sdk/tests/.
---

# CO-co06-h04: Team Assignment for Test Files

## Purpose  
Delegates team assignment for test files to a shared logic system based on directory structure and filename rules.

## When to Use  
- File paths starting with `sdk/tests/` require team assignment.  

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`).  

## Workflow  
[reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: path starts with sdk/tests/ | provides: team assignment based on directory and filename rules]

## Verification  
- Confirmed that `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` maps to `@example/quality` via condition b.  

## Constraints / Guardrails  
- Relies on the shared skill's prioritized conditions (a → b → c → d → e → f).  
- Assumes the shared skill correctly handles all directory and filename rules.  

## Output  
Team assignment: `@example/quality` for paths starting with `sdk/tests/`.
