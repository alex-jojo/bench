# Determine Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a test file path based on the repository's CODEOWNERS policy, evaluating the file path against specific conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, use the `payments-core-logic` skill to determine the team.
2. If the path does not start with `sdk/tests/`, check for directory components like `generated`, `v2`, or `models` (conditions c, d, e). Apply the first matching rule.
3. If none of the conditions are met, use the default team.

## Retrieved Lessons
- **CO-co02-h08**: Delegates team assignment for test files under `sdk/tests/` directories using `payments-core-logic`.
- **CO-co02-h10**: Identifies the correct team for files in `sdk/tests/` directories by delegating to `payments-core-logic`.
- **CO-co02-h15**: Delegates team ownership determination for test files under `sdk/tests/` using shared payments logic.

## Execution Checklist
1. **Check if the path starts with `sdk/tests/`**:
   - The given path is `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`, which starts with `sdk/tests/`.
   - This triggers condition b, so delegate to `payments-core-logic`.

2. **Evaluate conditions a, c, d, e in `payments-core-logic`**:
   - **Condition a**: The directory after `sdk/src/` or `sdk/tests/` is `payments`. The directory here is `orders`, so condition a is false.
   - **Condition c**: A directory component is `generated`. The path contains `generated`, so condition c is true.
   - **Condition d**: A directory component is `v2`. The path does not contain `v2`, so condition d is false.
   - **Condition e**: A directory component is `models`. The path does not contain `models`, so condition e is false.
   - **Default**: If none of the conditions are met, use the default team.

3. **Apply the first true condition**:
   - Since condition c is true (directory component `generated`), the team is determined based on this condition.

## Cautions
- Ensure the path is evaluated in the correct order of conditions. The default team is used only when none of the conditions are met.
- The `payments-core-logic` skill must be used to evaluate conditions a, c, d, e, and the default.
- The team for the given path is determined by the `generated` directory component, which maps to the `@example/payments` team based on the repository's CODEOWNERS policy.