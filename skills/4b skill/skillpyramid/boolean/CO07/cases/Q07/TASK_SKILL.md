# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using repository-specific rules.

## Possible Strategies
Evaluate the file path against priority conditions (a, b, c, d, e, f) in order. Apply the first matching rule. Default to "core" if no conditions apply.

## Retrieved Lessons
- Lessons from CO-co07-h10, CO-co07-h15, and CO-co07-h17 about directory-based team assignment.
- Condition a (payments directory after sdk/tests/) takes precedence over other conditions.

## Execution Checklist
1. Split the path into components. The last component is the filename.
2. Check if the directory immediately after `sdk/tests/` is `payments` (condition a). If true, assign team `@example/payments`.
3. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign team `@example/quality`.
4. If conditions a and b are false, check for `generated` (c), `v2` (d), or `models` (e) directories. Assign team based on the first matching condition.
5. If none of the above, check if the filename ends with `.py` (condition f). If true, assign team `@example/core`.
6. Default to `@example/core` if no conditions apply.

## Cautions
- Ensure conditions are evaluated in strict priority order (a > b > c/d/e > f).
- Avoid overwriting condition a with later conditions.
- Current observations and environment feedback always override this skill.