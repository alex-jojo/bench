# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. **Check for payments directory** (`sdk/src/payments/` or `sdk/tests/payments/`) → @example/payments
2. **Check for test prefix** (`sdk/tests/`) → @example/quality
3. **Check for generated/v2/models directories** (any depth) → @example/sdk-tooling
4. **Default to filename suffix** (`.py`) → @example/core

## Retrieved Lessons
- **CO-co03-h04**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are always assigned to `@example/payments`, overriding other conditions.
- **CO-co03-h02**: Paths containing `v2` in any directory level are labeled `@example/quality`, even if they satisfy other conditions.
- **CO-co03-h16**: `generated`, `v2`, or `models` directories typically map to `@example/sdk-tooling`, but exceptions exist when other conditions override.
- **sdk-team-ownership**: Explicit workflow prioritizes `a` (payments directory) first, then `b` (test prefix), then `c/d/e` (generated/v2/models), and finally `f` (filename suffix).

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - If **yes**, label as `@example/payments` and stop.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If **yes**, label as `@example/quality` and stop.
3. **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - If **yes**, label as `@example/sdk-tooling` and stop.
4. **Check condition f**: Does the filename end with `.py`?  
   - If **yes**, label as `@example/core` and stop.
5. **Default**: If none of the above, label as `@example/core`.

## Cautions
- **Ambiguity with `v2`**: Paths containing `v2` may override `a` (payments directory) in some contexts. Verify with additional observations.
- **Test files with generated/v2**: Paths starting with `sdk/tests/` and containing `generated`/`v2` may still map to `@example/quality` despite `c/d/e` conditions.
- **Filename suffix**: `.py` files are not guaranteed to map to `@example/core` if other conditions apply. Always evaluate all conditions in order.

Current observations and environment feedback always override this skill.