# determine-codeowner-team

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file based on its path, following the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check for the presence of `models` directory component (condition e).
3. Check for the presence of `v2` directory component (condition d).
4. Check for the presence of `generated` directory component (condition c).
5. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co03-h05**: Delegates team assignment for files in `sdk/tests/...` with `models` directories to `payments-module-logic`.
- **CO-co03-h17**: Analyzes file paths for payment module conditions (a, b, c, d, e, f) and applies team assignment based on condition priority.
- **CO-co03-h15**: Uses `payments-module-logic` for test files with `payments` context, ensuring consistency in team assignment.

## Execution Checklist
- **Check if the path starts with `sdk/tests/`**:
  - Path: `sdk/tests/orders/v2/custom/models/test_dispatch.py` → **True**.
- **Check for `models` directory component**:
  - Path contains `models` → **True**.
- **Check for `v2` directory component**:
  - Path contains `v2` → **True**.
- **Check for `generated` directory component**:
  - Path does not contain `generated` → **False**.
- **Apply condition priority**:
  - Conditions are evaluated in order: a > c/d/e > default.
  - Since `models` (e) is true, use `@example/core`.

## Cautions
- Ensure directory checks are depth-agnostic and prioritize condition order as specified.
- If the path starts with `sdk/tests/` but also contains `models`, the `models` condition takes precedence.
- The default team (`@example/core`) applies only when none of the conditions are met.
- Always verify that the team assignment aligns with the repository's CODEOWNERS policy.