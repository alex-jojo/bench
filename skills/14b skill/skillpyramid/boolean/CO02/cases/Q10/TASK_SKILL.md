# Path-to-Team Mapping Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code-ownership-assignment based on hierarchical path evaluation with prioritized conditions.

## Possible Strategies
Evaluate path components in strict order: 
1. Check for `payments` as immediate subdirectory of `sdk/src/` or `sdk/tests/` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` in any directory depth (conditions c/d/e) or `.py` extension (condition f)

## Retrieved Lessons
- **path-to-team-mapping-logic**: Hierarchical evaluation with strict condition order (a > b > c/d/e/f)
- **CO-co02-h17**: `v2` and `models` together map to `@example/core` if condition a is not met
- **CO-co02-h02**: `payments` as immediate subdirectory of `sdk/src/` maps to `@example/payments` regardless of deeper directories
- **CO-co02-h04**: Presence of `generated`, `v2`, or `models` in any depth maps to `@example/sdk-tooling` if conditions a/b are not met

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → Assign `@example/payments`
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → Assign `@example/quality`
3. **Check conditions c/d/e/f**: Does the path contain `generated`, `v2`, or `models` in any directory depth, or end with `.py`?
   - If yes → Assign `@example/sdk-tooling`
4. **Default**: If none of the above apply → Assign `@example/core`

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e/f)
- Later directories named `payments` are ignored after initial match
- File extension (`.ts`) does not affect team assignment
- Historical feedback may show conflicting examples, but original rules prioritize condition a

Current observations and environment feedback always override this skill.