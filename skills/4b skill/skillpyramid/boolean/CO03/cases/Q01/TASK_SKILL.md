# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check for the presence of "payments" directory immediately after `sdk/src/` or `sdk/tests/`.
2. Check if the path starts with `sdk/tests/`.
3. Check for any directory component that is exactly `generated`, `v2`, or `models`.
4. Check if the filename ends with `.py`.
5. Apply the first true condition in the order of priority.

## Retrieved Lessons
- If a directory component is `generated`, the team is `@example/payments` (from CO-co03-h16).
- If a directory component is `v2`, the team is `@example/quality` (from CO-co03-h07).
- If a directory component is `models`, the team is `@example/sdk-tooling` (from CO-co03-h12).
- If the path starts with `sdk/tests/`, the team is `@example/quality` (from CO-co03-h19).
- The default team is `@example/core` if none of the conditions are met.

## Execution Checklist
1. Split the file path into components.
2. Check if the directory immediately after `sdk/src/` is `payments`. If true, assign `@example/payments`.
3. Check if the path starts with `sdk/tests/`. If true, assign `@example/quality`.
4. Check if any directory component is `generated`. If true, assign `@example/payments`.
5. Check if any directory component is `v2`. If true, assign `@example/quality`.
6. Check if any directory component is `models`. If true, assign `@example/sdk-tooling`.
7. If none of the above, check if the filename ends with `.py`. If true, assign `@example/core`.
8. If none of the conditions are met, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in the specified order.
- The presence of multiple conditions (e.g., `generated` and `v2`) should prioritize the first true condition.
- The default team (`@example/core`) is only used when none of the specific conditions are met.
- The correct team is determined by the first true condition in the ordered list of checks.