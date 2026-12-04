---
name: path-to-team-mapping
description: |
  Ordered evaluation of path conditions to assign team ownership based on directory structure and file type.
---

# Path-to-Team Mapping  

## Purpose  
Determine the correct team ownership for a file path by evaluating conditions in a strict hierarchy: **a (payments module)** → **b (test suite)** → **c/d/e (generated/v2/models)** → **default (core)**.  

## When to Use  
When assigning team ownership to a file path in the `sdk` directory, based on its structure and components.  

## Inputs / Expected Context  
- A file path under `sdk/src/` or `sdk/tests/`.  
- Directory components (e.g., `payments`, `generated`, `v2`, `models`).  
- Filename (e.g., `.py` or `.ts`).  

## Workflow  
1. **Check for `payments` module**:  
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.  
2. **Check for test suite**:  
   - If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign to `@example/quality`.  
3. **Check for generated/v2/models**:  
   - If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
4. **Default fallback**:  
   - If none of the above apply, assign to `@example/core`.  

## Verification  
- Confirm the file path matches the condition hierarchy.  
- Ensure no higher-priority condition overrides the result.  

## Constraints / Guardrails  
- **Condition precedence is strict**: `a` > `b` > `c/d/e` > `core`.  
- **Generated/v2/models override test suite** if they appear in the path.  
- **Filename extensions (e.g., `.py`)** are not part of the primary condition hierarchy but may influence team assignments in specific cases (e.g., `@example/sdk-tooling` for `.py` files with `models`).  

## Output  
Team ownership label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`.
