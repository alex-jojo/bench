# Path Ownership Evaluation for CODEOWNERS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into CODEOWNERS teams based on a strict hierarchical evaluation of path components.

## Possible Strategies
Evaluate path conditions in strict order: 
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Check if filename ends with `.py` (condition f)
5. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co06-h01**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` map directly to `@example/payments` regardless of deeper components.
- **hierarchical-path-evaluation**: Condition evaluation follows strict priority (a > b > c/d/e > f) with no overrides from later conditions.
- **CO-co06-h08**: Paths starting with `sdk/tests/` map to `@example/core` unless higher-priority conditions apply.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? 
   - If yes → Assign `@example/payments`
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If yes → Assign `@example/core`
3. **Check Conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` directories at any depth?
   - If `generated` and `models` both present → Assign `@example/core` (CO-co06-h15)
   - If only `generated`/`v2`/`models` present → Assign `@example/sdk-tooling` (CO-co06-h02)
4. **Check Condition f**: Does the filename end with `.py`?
   - If yes → Assign `@example/sdk-tooling` (CO-co06-h05)
5. **Default**: Assign `@example/core`

## Cautions
- Strictly follow evaluation order: condition a must be checked before b, and b before c/d/e.
- `sdk/tests/` paths default to `@example/core` unless overridden by condition a.
- Presence of `generated`/`v2`/`models` only applies if conditions a and b are false.
- `.py` files are only considered if no higher conditions match.

Current observations and environment feedback always override this skill.