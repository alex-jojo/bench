# File-Path-to-Team-Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file path in the `sdk/` directory structure based on hierarchical conditions. The allowed labels are `@example/payments`, `@example/quality`, `@example/core`, and `@example/sdk-tooling`.

## Possible Strategies
Evaluate the file path against three ordered conditions:
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Condition b**: If the path starts with `sdk/tests/` (and condition a is false), assign to `@example/quality`.
3. **Condition c/d/e + f**: If the path contains `generated`, `v2`, or `models` at any depth **and** the filename ends with `.py` (and conditions a and b are false), assign to `@example/core`.
4. **Default**: If none of the above apply, assign to `@example/sdk-tooling`.

## Retrieved Lessons
- **path-to-team-mapping-rules**: Provides the foundational logic for mapping path components to team ownership. Specifically:
  - Condition a takes precedence over condition b.
  - Presence of `generated`, `v2`, or `models` directories overrides condition b **only if condition a is false**.
  - File extensions like `.py` are only relevant when combined with `generated`, `v2`, or `models` directories.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If **yes**, assign `@example/payments`.
   - If **no**, proceed.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If **yes**, assign `@example/quality`.
   - If **no**, proceed.
3. **Check condition c/d/e + f**:
   - Does the path contain `generated`, `v2`, or `models` at any depth **and** does the filename end with `.py`?
   - If **yes**, assign `@example/core`.
   - If **no**, proceed.
4. **Default**: Assign `@example/sdk-tooling`.

## Cautions
- Always evaluate conditions in strict order (a → b → c/d/e + f).
- `generated`, `v2`, or `models` directories only affect the outcome if **condition a is false**.
- File extensions like `.py` are only relevant when combined with `generated`, `v2`, or `models` directories.
- Avoid assuming `@example/core` applies to `sdk/tests/` paths unless `generated`, `v2`, or `models` are explicitly present.

Current observations and environment feedback always override this skill.