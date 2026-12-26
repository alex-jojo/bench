# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a code repository using path-based rules and CODEOWNERS policy.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, prioritizing conditions that match directory structures over filename extensions.

## Retrieved Lessons
- **CO-co09-h02**: Recognize that paths starting with `sdk/tests/payments/` map to `@example/core` as per trajectory H02.
- **CO-co09-h13**: Understand that the presence of `payments` immediately after `sdk/src/` or `sdk/tests/` maps to `@example/payments` (as in trajectory H13).
- **CO-co09-h04**: Apply the rule that the `payments` directory under `sdk/tests/` is a primary ownership indicator for `@example/payments`.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign to `@example/payments` (per CO-co09-h13 and CO-co09-h04). However, note that CO-co09-h02 maps this to `@example/core` in its example, which may indicate a conflict.
2. **If Condition a is not met**, check Condition b: Does the path start with `sdk/tests/`? If yes, assign to `@example/core` (as per CO-co09-h02's example, but this conflicts with other skills).
3. **If neither a nor b is met**, check for directory components `generated`, `v2`, or `models` (conditions c/d/e). If any are present, assign to `@example/sdk-tooling` (per CO-co09-h06) or `@example/quality` (per CO-co09-h07).
4. **Default**: If no conditions match, assign to `@example/core`.

## Cautions
- Avoid assuming team ownership based on filename extensions alone (e.g., `.test.ts`).
- Do not consider nested `payments` directories beyond the immediate child of `sdk/src/` or `sdk/tests/`.
- Ensure condition evaluation order follows `a > b > (c/d/e)` priority.
- Conflicting mappings between retrieved skills (e.g., CO-co09-h02 vs. CO-co09-h13) may require additional context or policy clarification.
- The example in CO-co09-h02 maps `sdk/tests/payments/` to `@example/core`, but other skills suggest `@example/payments`. This discrepancy may need resolution based on the repository's actual CODEOWNERS policy.

Current observations and environment feedback always override this skill.