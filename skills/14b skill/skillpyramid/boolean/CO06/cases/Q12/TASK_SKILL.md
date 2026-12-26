# Path Ownership Evaluation for Code Repository

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a code repository using hierarchical path conditions to assign the correct team label.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, prioritizing payments module, test files, and generated/model/v2 directories.

## Retrieved Lessons
- **CO-co06-h01**: When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, it maps to `@example/payments` regardless of deeper components.
- **hierarchical-path-evaluation**: Conditions must be evaluated in strict order (a > b > c/d/e > f), with the first-matching condition determining the team.
- **CO-co06-h08**: Paths starting with `sdk/tests/` map to `@example/core` unless overridden by higher-priority conditions.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign `@example/payments`.
2. **Check Condition b**: If condition a is false, does the path start with `sdk/tests/`? If yes, assign `@example/core`.
3. **Check Conditions c/d/e**: If neither a nor b applies, check for presence of `generated`, `v2`, or `models` directories at any depth:
   - If all three (`generated`, `v2`, `models`) are present, assign `@example/core`.
   - If only one or two are present, assign `@example/sdk-tooling`.
4. **Check Condition f**: If none of the above apply and the filename ends with `.py`, assign `@example/sdk-tooling`.
5. **Default**: If no conditions match, assign `@example/core`.

## Cautions
- Ensure condition evaluation order is strictly followed (a > b > c/d/e > f).
- Avoid assuming `sdk/tests/` paths automatically map to `@example/quality` without checking earlier conditions.
- Do not conflate directory depth with condition priority (e.g., `models` in a deeper directory still satisfies condition e).
- Ensure `.py` files (condition f) are only considered if no higher-priority conditions apply.

Current observations and environment feedback always override this skill.