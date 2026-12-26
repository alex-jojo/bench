---
name: CO-co06-h08
description: |
  Applies directory and filename rules to assign file paths to specific teams using a standardized workflow.
---

# Team Assignment Based on Directory Structure and Filename Suffix  

## Purpose  
Applies directory and filename rules to assign file paths to specific teams using a standardized workflow.  

## When to Use  
- Paths need team assignment based on directory structure (payments, tests, generated, v2, models) and filename suffix (.py).  

## Inputs / Expected Context  
- File path (e.g., `sdk/tests/orders/v1/custom/models/test_dispatch.py`).  

## Workflow  
1. [reuse skill: team-assignment-based-on-directory-structure-and-filename-suffix | when: file path | provides: team assignment]  
   - This skill systematically evaluates the file path against prioritized conditions to determine the correct team.  

## Verification  
- Test with paths like `sdk/src/payments/...` (payments), `sdk/tests/...` (quality), `generated/...` (sdk-tooling), `v2/...` (core), `models/...` (core), and `.py` files (core).  

## Constraints / Guardrails  
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.  
- `.py` files only override if no other conditions apply.  

## Output  
Team assignment: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`, or default `@example/core`.
