# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the ordered conditions (a, b, c, d, e) and apply the first matching rule. If none apply, use the default.

## Retrieved Lessons
- **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) takes precedence over other conditions when applicable.
- **Condition b** (path starts with `sdk/tests/`) is checked after condition a.
- **Condition c** (directory component `generated`), **d** (`v2`), and **e** (`models`) are checked only if earlier conditions are not met.
- The default team is `@example/core` if no conditions apply.

## Execution Checklist
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check conditions c, d, e**: If any of these directories exist at any depth, assign accordingly (but only if earlier conditions are not met).
4. **Default**: If none of the conditions apply, assign to `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order. Conflicting examples in retrieved skills may require manual verification.
- The path `sdk/tests/payments/...` satisfies condition a, which takes precedence over condition b.
- Always prioritize `payments` when the path begins with `sdk/src/payments/` or `sdk/tests/payments/`.