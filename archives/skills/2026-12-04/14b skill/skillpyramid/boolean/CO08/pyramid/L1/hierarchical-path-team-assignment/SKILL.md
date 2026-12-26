---
name: hierarchical-path-team-assignment
description: |
  Determine file ownership based on hierarchical path conditions with precedence rules
---

# Hierarchical Path-Based Team Assignment  

## Purpose  
Assign files to teams based on a layered decision tree of path conditions, where higher-priority rules override lower ones.  

## When to Use  
When evaluating file paths to determine which team owns them, especially in SDK or test directories with nested structures.  

## Inputs / Expected Context  
- File path (e.g., `sdk/src/payments/v2/generated/models/file.py`)  
- Directory components (`payments`, `generated`, `models`, `v2`, `tests`)  
- File extension (e.g., `.py`, `.ts`)  

## Workflow  
1. **Check for immediate `payments` directory** after `sdk/src/` or `sdk/tests/` (highest priority):  
   - Assign to `@example/payments` if true.  
2. **If not**, check if path starts with `sdk/tests/`:  
   - If true, evaluate nested conditions:  
     - `generated`, `models`, or `v2` directories → `@example/quality` or `@example/sdk-tooling` (depending on file type).  
     - `.py` files in `generated`/`models` → `@example/sdk-tooling`.  
3. **If not**, check for `generated`, `models`, or `v2` directories at any depth:  
   - `.py` files → `@example/sdk-tooling`.  
   - Non-`.py` files → `@example/core` or `@example/quality` (depending on context).  
4. **Default to `@example/core`** for unclassified cases.  

## Verification  
- Confirm the order of condition checks (e.g., `payments` > `tests` > `generated/models/v2`).  
- Validate file type and directory presence for final team assignment.  

## Constraints / Guardrails  
- Avoid assuming `.py` files always go to `@example/sdk-tooling` unless in `generated`/`models` contexts.  
- `sdk/tests/` paths with `payments` override other conditions.  
- Default to `@example/core` only when no specific rules apply.  

## Output  
Team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on hierarchical path evaluation.
