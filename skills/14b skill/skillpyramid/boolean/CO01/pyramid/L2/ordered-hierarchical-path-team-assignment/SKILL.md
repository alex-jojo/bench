---
name: ordered-hierarchical-path-team-assignment
description: |
  Determine file ownership by evaluating path conditions in a strict hierarchical order.
---

# Ordered Hierarchical Path-Based Team Assignment

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## When to Use
When determining which team (e.g., payments, quality, sdk-tooling, core) owns a file based on its path in a codebase, especially when multiple conditions could apply.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/refund_codec.py`)
- No prior context required beyond the path itself

## Workflow
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.  
   - This takes precedence over all other conditions.  
   - Example: `sdk/src/payments/v2/models/` → `@example/payments`.  

2. **Condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign `@example/quality`.  
   - Overrides conditions c/d/e if met.  
   - Example: `sdk/tests/orders/v1/models/` → `@example/quality`.  

3. **Condition c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.  
   - Applies to all non-test files in these directories.  
   - Example: `sdk/src/orders/v2/generated/models/` → `@example/sdk-tooling`.  

4. **Default**: If none of the above apply, assign `@example/core`.  
   - Example: `sdk/src/orders/v1/custom/codecs/` → `@example/core`.  

## Verification
Confirm the file path matches the first true condition in the above order and maps to the correct team label. Use explicit checks for each condition in sequence to ensure correctness.

## Constraints / Guardrails
- **Strict Order**: Conditions are evaluated in sequence; earlier conditions override later ones.  
- **Depth-Insensitive Checks**: Directories like `generated`, `v2`, or `models` are checked at any depth.  
- **No File Extension Priority**: File extensions (e.g., `.py`) are not explicitly evaluated unless part of condition a.  
- **No Overlapping Rules**: Ensure no lower-level skill overrides the hierarchical evaluation logic.

## Output
A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the hierarchical path evaluation.
