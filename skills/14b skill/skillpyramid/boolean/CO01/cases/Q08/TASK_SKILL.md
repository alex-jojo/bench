# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the repository team that owns a file based on its path using a strict hierarchical evaluation of conditions.

## Possible Strategies
Evaluate the file path against ordered conditions (a > b > c/d/e > f) to select the appropriate team label. Prioritize directory structure patterns over filename extensions.

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Evaluates conditions in order for team assignment
- **path-based-team-assignment-logic**: Uses directory structure to determine ownership
- **CO-co01-h02**: Maps specific path components to team labels when conditions conflict
- **CO-co01-h09**: Assigns `@example/quality` when `sdk/tests/` paths contain `generated` or `v2`
- **CO-co01-h11**: Prioritizes `v2` and `models` directories for `@example/core` assignment

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If true, assign to `@example/payments` (based on immediate `payments` directory under `sdk/src` or `sdk/tests`)
2. **If a is false, check condition b**: Does the path start with `sdk/tests/`?
   - If true and contains `generated`/`v2`/`models` (conditions c/d/e), assign to `@example/quality`
3. **If b is false, check for any directory component containing `generated`/`v2`/`models`** (conditions c/d/e):
   - If true, assign to `@example/sdk-tooling` (unless overridden by higher priority conditions)
4. **If none of the above, check if filename ends with `.py`** (condition f):
   - If true, assign to `@example/sdk-tooling`
5. **Default**: Assign to `@example/core` if no conditions match

## Cautions
- Strictly follow condition order: a > b > c/d/e > f
- Default to `@example/core` only when all conditions fail
- Verify that `@example/payments` is assigned when condition a is true, even if other conditions (c/d/e) are also met
- Do not assume filename extensions override directory-based conditions
- Use historical feedback to refine mappings when conditions conflict

Current observations and environment feedback always override this skill.