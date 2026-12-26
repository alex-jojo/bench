# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify files into code ownership teams based on path patterns and CODEOWNERS policy.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, defaulting to core if no conditions match.

## Retrieved Lessons
- CO-co04-h03: Map `sdk/tests/` paths to `@example/quality` when condition b is true.
- CO-co04-h19: Prioritize `b AND f` for `@example/sdk-tooling` (but f is not met here).
- CO-co04-h10: Assign `@example/payments` only when condition a is explicitly true (not applicable here).

## Execution Checklist
1. Split path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` into components: `['sdk', 'tests', 'orders', 'v2', 'custom', 'codecs', 'dispatch_codec.test.ts']`
2. Check condition a: Is the directory immediately after `sdk/tests/` exactly `payments`? ❌ (`orders` instead of `payments`)
3. Check condition b: Does the path start with `sdk/tests/`? ✅ (True)
4. Check condition c/d/e: Does the path contain `generated`, `v2`, or `models`? ✅ (`v2` is present)
5. Apply rule: Since condition b is true, assign to `@example/quality` (per CO-co04-h03). Do not evaluate c/d/e since b takes precedence.

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c/d/e).
- Verify that filename extensions (like `.test.ts`) don't affect condition b evaluation.
- Confirm that `v2` directories are evaluated after condition b (which is already true here).

Current observations and environment feedback always override this skill.