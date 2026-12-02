# Payments Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path based on its directory structure according to the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path meets condition a: "payments" directory immediately after `sdk/src/` or `sdk/tests/`.
2. If condition a is true, assign to `@example/payments`.
3. If condition a is false, check if the path starts with `sdk/tests/` → assign to `@example/quality`.
4. If conditions 1 and 2 fail, check for `generated`, `v2`, or `models` in any directory → assign to `@example/sdk-tooling`.
5. If none of the above, assign to `@example/core`.

## Retrieved Lessons
- **payments-team-determination**: Prioritizes checking the "payments" directory immediately after `sdk/src/` or `sdk/tests/`.
- **sdk-team-assignment-pattern**: Emphasizes evaluating conditions in order: payments → tests → generated/v2/models → default.
- **CO-co05-h04**: Confirms that paths like `sdk/src/payments/v2/custom/models/...` map to `@example/payments`.

## Execution Checklist
- **Check path structure**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  ✅ Yes for `sdk/src/payments/...` → Assign to `@example/payments`.
- **Verify no conflicting conditions**: Even though `v2`, `generated`, and `models` are present, condition a takes precedence.
- **Confirm team assignment**: The first applicable condition (a) determines the team.

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → default.
- Avoid conflating directory depth with immediate parent relationships (e.g., `generated/models` does not override `payments` if it's a deeper directory).
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.