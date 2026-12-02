---
name: CO-co06-h15
description: |
  Delegates team assignment to shared skill for paths in sdk/tests/ using prioritized directory and filename rules.
---

# CO-co06-h15: Team Assignment for Test Paths

## Purpose  
Delegates team assignment to a shared skill for paths in `sdk/tests/` using prioritized directory and filename rules.

## When to Use  
- File paths in `sdk/tests/` (including subdirectories).  

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/orders/v1/generated/models/test_dispatch.py`).  

## Workflow  
1. [reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: path starts with sdk/tests/ | provides: team assignment based on directory structure and filename]  

## Verification  
- Test with `sdk/tests/orders/v1/generated/models/test_dispatch.py` → `@example/core`  
- Test with `sdk/tests/utils/v2/test_utils.py` → `@example/core`  
- Test with `sdk/tests/models/model_test.py` → `@example/core`  

## Constraints / Guardrails  
- Only applies to paths in `sdk/tests/`.  
- Delegates to shared skill for consistent team assignment logic.  

## Output  
Team assignment: `@example/core` when conditions are met.
