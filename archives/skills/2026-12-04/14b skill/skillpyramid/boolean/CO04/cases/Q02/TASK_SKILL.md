# Codeowners Path-to-Team Mapper

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into CODEOWNERS teams based on directory structure and filename patterns using ordered conditions

## Possible Strategies
Evaluate path against ordered conditions:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check if any directory component is `generated`, `v2`, or `models` AND filename ends with `.py` (condition c/d/e + f)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- From payments-path-rule: Condition a takes precedence over all other conditions. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately.
- From CO-co04-h19: Paths starting with `sdk/tests/` map to `@example/sdk-tooling` unless overridden by deeper conditions.
- From CO-co04-h18: Paths containing `v2` or `models` directories with `.py` files map to `@example/sdk-tooling` unless a higher condition is met.
- From CO-co04-h02: If none of conditions a, b, c, d, e, or f are met, default to `@example/core`.

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/custom/models/dispatch.ts`
2. Check condition a: Directory after `sdk/src/` is `orders` (not `payments`) ❌
3. Check condition b: Path starts with `sdk/src/` (not `sdk/tests/`) ❌
4. Check condition c/d/e: Contains `models` directory ✅
5. Check condition f: Filename ends with `.ts` (not `.py`) ❌
6. Since condition 3 (c/d/e + f) is false, no team assigned through conditions
7. Default to `@example/core` as no conditions match

## Cautions
- Default team assignment assumes `@example/core` when no explicit rules apply
- Condition evaluation order is critical: a > b > (c/d/e + f)
- Filenames ending in `.ts` do not trigger condition 3 which requires `.py`
- The presence of `models` directory alone without `.py` extension does not map to any specific team

Current observations and environment feedback always override this skill.