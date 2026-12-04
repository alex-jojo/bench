# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate path components in order of priority: payments directories first, then test suite indicators, followed by model/generation markers, with a fallback to core team.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Prioritizes payments directories for team assignment
- **sdk-path-team-mapping**: Establishes abstract pattern for hierarchical path evaluation
- **path-to-team-mapping**: Defines ordered condition evaluation for directory structure
- **CO-co05-h05**: Confirms that generated/v2 directories override payments module assignment
- **CO-co05-h07**: Confirms that v2 and models directories take precedence over payments module

## Execution Checklist
1. **Check for Payments Module (a)**  
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`  
   - *Example:* `sdk/tests/payments/...` → `@example/payments`

2. **Check for Test Suite (b)**  
   - If the path starts with `sdk/tests/` but is **not** under `payments`, assign to `@example/quality`  
   - *Example:* `sdk/tests/orders/...` → `@example/quality`

3. **Check for Generated/v2/Models (c/d/e)**  
   - If any directory component is `generated`, `v2`, or `models` at any depth:  
     - If filename ends with `.py`, assign to `@example/sdk-tooling`  
     - Otherwise, assign to `@example/core`  
   - *Example:* `sdk/tests/payments/v2/models/...` → `@example/sdk-tooling` (even if under payments)

4. **Default to Core**  
   - If none of the above apply, assign to `@example/core`  
   - *Example:* `sdk/src/core/...` → `@example/core`

## Cautions
- **Strict Evaluation Order**: Payments module (a) > Test suite (b) > Generated/v2/models (c/d/e) > Core
- **Override Behavior**: Generated/v2/models directories override test suite and payments module assignments
- **File Extension**: `.py` files with generated/models directories map to `@example/sdk-tooling`
- **Core as Fallback**: Only used when no other conditions apply
- **Ignore Later Payments**: If a path starts with `sdk/tests/payments/`, ignore any later `payments` directories

Current observations and environment feedback always override this skill.