---
name: hierarchical-path-team-assignment
description: |
  Determine team ownership based on hierarchical path evaluation with ordered condition precedence
---

# Hierarchical Path-Based Team Assignment  

## Purpose  
Evaluate file paths using a structured condition hierarchy to assign ownership to the correct team, prioritizing specific directory patterns and file types.  

## When to Use  
When determining which team owns a file path in a monorepo, especially for SDK modules, test files, or generated code.  

## Inputs / Expected Context  
- A file path string (e.g., `sdk/src/payments/v1/generated/models/refund.py`)  
- Knowledge of the condition hierarchy:  
  1. Payments module priority  
  2. Test-specific directories  
  3. Generated/models + .py  
  4. Default fallback  

## Workflow  
1. **Check for Payments Module**  
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), assign to `@example/payments` **unless** overridden by a later condition.  
   - Example: `sdk/tests/payments/v2/...` → `@example/payments`  

2. **Evaluate Test-Specific Directories**  
   - If the path starts with `sdk/tests/` (condition b) and contains `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/core` or `@example/sdk-tooling` based on context.  
   - Example: `sdk/tests/orders/v2/generated/...` → `@example/core`  

3. **Check for Generated/Models + .py**  
   - If the path contains `generated`, `v2`, or `models` **and** ends with `.py` (conditions c/d/e + f), assign to `@example/core`.  
   - Example: `sdk/src/core/models/user.py` → `@example/core`  

4. **Default Fallback**  
   - If none of the above apply, assign to `@example/quality` (for test files) or `@example/core` (for unclassified files).  
   - Example: `sdk/src/other_module/file.ts` → `@example/core`  

## Verification  
- Confirm that condition a (payments module) is evaluated first and takes precedence unless explicitly overridden.  
- Ensure test-specific directories (condition b) are only evaluated if condition a is false.  
- Validate that `generated`/`models` + `.py` (conditions c/e + f) are prioritized over default assignments.  

## Constraints / Guardrails  
- **Condition Order is Critical**: Lower-level conditions (e.g., `generated`/`models`) must never override higher-priority conditions (e.g., `payments` module).  
- **Edge Cases**:  
  - Nested directories (e.g., `sdk/tests/payments/v2/...`) still fall under `@example/payments` if condition a is met.  
  - `.py` files in non-test contexts (e.g., `sdk/src/core/models/file.py`) may map to `@example/core` or `@example/payments` depending on directory structure.  

## Output  
A team label (`@example/payments`, `@example/core`, `@example/quality`, or `@example/sdk-tooling`) based on the hierarchical evaluation of the file path.
