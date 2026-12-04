---
name: payments-module-generated-models-to-quality
description: |
  Assigns payment module files with generated/models/v2 directories (excluding .py) to @example/quality
---

# Payments Module with Generated/Modelled Files → Quality Team  

## Purpose  
Identify payment module files containing `generated`, `models`, or `v2` directories (at any depth) that should be assigned to the quality team, excluding Python files.  

## When to Use  
When evaluating file paths under `sdk/src/payments/` or `sdk/tests/` that contain `generated`, `models`, or `v2` directories but do not end with `.py`.  

## Inputs / Expected Context  
- File path containing `sdk/src/payments/` or `sdk/tests/`  
- Presence of `generated`, `models`, or `v2` directories at any depth  
- File extension (to exclude `.py` files)  

## Workflow  
1. Check if path contains `generated`, `models`, or `v2` directories at any depth.  
2. If yes, verify the file does **not** end with `.py`.  
3. If both conditions are met, assign to `@example/quality`.  
4. If path starts with `sdk/tests/`, directly assign to `@example/quality` regardless of other factors.  
5. For `.py` files in `sdk/src/payments/`, fallback to `@example/payments` or `@example/sdk-tooling` based on other rules.  

## Verification  
- Confirm presence of `generated`, `models`, or `v2` in path  
- Validate file extension is not `.py`  
- Ensure `sdk/src/payments/` or `sdk/tests/` prefix is present  

## Constraints / Guardrails  
- Does not apply to `.py` files (handled by separate rules)  
- `sdk/tests/` paths override this rule and directly map to `@example/quality`  
- Requires explicit exclusion of `.py` files to avoid conflicts with SDK-tooling assignments  

## Output  
Assignment to `@example/quality` for non-Python files in payment modules with generated/models/v2 directories, or `@example/sdk-tooling` for Python files in those contexts.
