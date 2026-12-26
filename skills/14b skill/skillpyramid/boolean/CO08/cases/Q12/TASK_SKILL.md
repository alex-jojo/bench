# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to the correct team using a prioritized set of conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to select the first matching team label, defaulting to @example/core if no conditions are met.

## Retrieved Lessons
- "path-to-team-mapping-rules" (provides hierarchical condition evaluation framework for code ownership)

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?  
   - For path `sdk/src/orders/v1/custom/models/dispatch.py`: No, the directory is `orders`.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - For path `sdk/src/orders/v1/custom/models/dispatch.py`: No, it starts with `sdk/src/`.

3. **Check condition c/d/e**: Does any directory component equal `generated`, `v2`, or `models`?  
   - For path `sdk/src/orders/v1/custom/models/dispatch.py`: Yes, the component `models` is present.

4. **Assign team label**:  
   - If condition a is true → `@example/payments`  
   - If condition b is true → `@example/quality`  
   - If condition c/d/e is true → `@example/core`  
   - Default → `@example/sdk-tooling`

## Cautions
- Ambiguity in mapping conditions c/d/e to specific teams requires explicit rule definitions.
- Default fallback may not align with actual team ownership policies.
- Ensure `generated`, `v2`, or `models` are checked at any depth, not just immediate parent directories.

Current observations and environment feedback always override this skill.