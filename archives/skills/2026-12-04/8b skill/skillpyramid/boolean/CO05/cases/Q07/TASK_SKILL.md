# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on predefined conditions and default rules.

## Possible Strategies
1. Parse the file path into directory components.
2. Check if condition a (payments directory) is met.
3. Check if condition b (tests path) is met.
4. Check if any of conditions c/d/e (generated/v2/models) are present.
5. Apply default rule if all conditions fail.

## Retrieved Lessons
- **Condition a (payments directory)** maps to `@example/payments` if the directory immediately after `sdk/tests/` is exactly `payments`.
- **Condition b (tests path)** maps to `@example/quality` if the path starts with `sdk/tests/`.
- **Conditions c/d/e (generated/v2/models)** map to `@example/sdk-tooling` if any directory component matches.
- **Default (filename ends with .py)** maps to `@example/core` if none of the conditions apply.

## Execution Checklist
1. **Check condition a**: Verify if the directory after `sdk/tests/` is `payments`. If true, assign `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign `@example/quality` (this takes precedence over other conditions).
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Default**: If none of the conditions are met, assign `@example/core` based on the filename ending with `.py`.

## Cautions
- **Ambiguity in condition prioritization**: Condition b (tests path) takes precedence over conditions c/d/e and the default.
- **Conflicting examples**: Some examples suggest condition c/d/e might map to `@example/core`, but the default rule is applied if no conditions are met.
- **Verify condition order**: Ensure conditions are checked in the correct order (a → b → c/d/e) to avoid misclassification.

Current observations and environment feedback always override this skill.