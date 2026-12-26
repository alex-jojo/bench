---
name: hierarchical-path-team-assignment
description: |
  Determine file ownership based on hierarchical path conditions in ordered priority.
---

# Hierarchical Path-Based Team Assignment  

## Purpose  
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions.  

## When to Use  
When determining which team (e.g., payments, quality, sdk-tooling, core) owns a file based on its path in a codebase.  

## Inputs / Expected Context  
- A file path string (e.g., `sdk/src/payments/v2/generated/refund_codec.py`)  
- No prior context required beyond the path itself  

## Workflow  
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.  
2. **Check Condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign `@example/quality`.  
3. **Check Condition c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.  
4. **Default**: If none of the above apply, assign `@example/core`.  

## Verification  
Confirm the file path matches the first true condition in the above order and maps to the correct team label.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order; earlier conditions override later ones.  
- Directory checks for c/d/e apply to any depth in the path.  
- File extensions (e.g., `.py`) are not explicitly evaluated unless part of condition a.  

## Output  
A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the hierarchical path evaluation.
