# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path in a codebase based on a strict order of conditions, with fallback to a default team if no conditions match.

## Possible Strategies
Evaluate the file path against the following conditions in order:
1. **Condition a**: Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If true, assign to `@example/payments`.
2. **Condition b**: If condition a fails, check if the path starts with `sdk/tests/`. If true, assign to `@example/quality`.
3. **Condition c/d/e/f**: If conditions a and b fail, check if any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py`. If true, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Provides the pattern for hierarchical condition evaluation.
- **path-based-team-assignment-logic**: Establishes the relationship between path components and team labels.
- **CO-co01-h14**: Confirms that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments`.
- **CO-co01-h02**: Demonstrates that when condition a is true but other conditions (c/d/e) are present, the team is still `@example/payments` unless the filename does not end with `.py` (which is not the case here).

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If **true**, assign `@example/payments`.
   - If **false**, proceed to condition b.
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If **true**, assign `@example/quality`.
   - If **false**, proceed to condition c/d/e/f.
3. **Check Condition c/d/e/f**: Does the path contain any directory component of `generated`, `v2`, or `models` **and** does the filename end with `.py`?
   - If **true**, assign `@example/sdk-tooling`.
   - If **false**, proceed to default.
4. **Default**: Assign `@example/core`.

## Cautions
- **Condition precedence is critical**: Always evaluate conditions in the specified order (a → b → c/d/e/f → default).
- **Generated directories at any depth** may influence condition c/d/e/f, but only if paired with a `.py` filename.
- **File extension** (`.py`) is a critical factor for condition c/d/e/f; without it, the path defaults to `@example/core`.

Current observations and environment feedback always override this skill.