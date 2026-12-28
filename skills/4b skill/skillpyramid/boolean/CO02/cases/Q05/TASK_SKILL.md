# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against conditions in order: a (payments directory after sdk/src/ or sdk/tests/), then b (path starts with sdk/tests/), then c (directory component is generated), d (directory component is v2), and e (directory component is models). The first true condition determines the team.

## Retrieved Lessons
- **CO-co02-h09**: If the path starts with `sdk/src/payments/`, the team is `@example/payments`.
- **CO-co02-h14**: If the path starts with `sdk/tests/`, the team is `@example/quality` unless overridden by other conditions.
- **CO-co02-h03**: Files in `sdk/tests/` with `generated/models/` may belong to `@example/payments`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - For `sdk/tests/payments/v2/generated/models/refund.test.ts`, the directory after `sdk/tests/` is `payments` → **Condition a is true**.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes → **Condition b is true**, but condition a takes precedence.
3. **Check condition c/d/e**: Are there directories `generated`, `v2`, or `models`?  
   - `generated` and `models` are present, but condition a already determines the team.
4. **Default**: If none of the conditions apply, use `@example/core`.

## Cautions
- Conditions are evaluated in order: a → b → c/d/e.  
- Conflicting conditions (e.g., a and b) prioritize earlier conditions.  
- Ensure the path is parsed correctly, especially nested directories.  
- Always verify the order of condition evaluation against the repository's policy.