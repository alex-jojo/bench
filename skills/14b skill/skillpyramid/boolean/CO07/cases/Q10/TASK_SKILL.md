# Path-to-Team Mapping for CODEOWNERS Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on the repository's CODEOWNERS policy, prioritizing the `payments` module override rule.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) first.
2. If condition a is met, assign `@example/payments` unconditionally.
3. If not, check if the path starts with `sdk/tests/` (condition b) and assign `@example/quality` unless overridden.
4. If neither a nor b apply, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) and assign `@example/sdk-tooling` if applicable.
5. Default to `@example/core` if no conditions match.

## Retrieved Lessons
- **sdk-path-to-payments-team**: Maps paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to `@example/payments` unconditionally.
- **CO-co07-h06**: Ensures paths in `sdk/tests/` but not `payments` are assigned to `@example/quality`.
- **CO-co07-h02**: Handles custom/v1/models in test directories by prioritizing `sdk/tests/` for `@example/quality`.
- **CO-co07-h19**: Delegates `payments` module detection to the shared `sdk-path-to-payments-team` rule.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign `@example/payments` (uses `sdk-path-to-payments-team` rule).
2. **Check condition b**: Does the path start with `sdk/tests/` but not `payments`?
   - If yes, assign `@example/quality`.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes, assign `@example/sdk-tooling`.
4. **Default**: If none apply, assign `@example/core`.

## Cautions
- Strictly follow evaluation order: a > b > c/d/e. Later directories named `payments` should be ignored.
- The filename's `.py` extension (fact f) is not part of team determination.
- The default team (`@example/core`) is only used when no other conditions match.

Current observations and environment feedback always override this skill.