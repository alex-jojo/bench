# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify files into CODEOWNERS teams based on path structure and predefined rules

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` in path (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- CO-co04-h02: Files in `sdk/src/orders/v2/...` with no matching conditions default to `@example/core`
- CO-co04-h10: Directories named `payments` immediately after `sdk/src/` or `sdk/tests/` map to `@example/payments`
- CO-co04-h19: Paths starting with `sdk/tests/` and ending with `.py` map to `@example/sdk-tooling`

## Execution Checklist
1. Split path into components: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`
2. Check condition a: Directory after `sdk/src/` is `orders` ❌
3. Check condition b: Path starts with `sdk/tests/` ❌
4. Check condition c/d/e: 
   - `generated` ❌
   - `v2` ✅
   - `models` ❌
5. Apply mapping: 
   - Condition d (v2) is true → `@example/sdk-tooling`

## Cautions
- Must evaluate conditions in strict order: a > b > c/d/e
- Default to `@example/core` only when no conditions match
- Avoid assuming filename extensions affect ownership
- Conflicting historical data (e.g., `sdk/tests/` mapping to both `@example/quality` and `@example/sdk-tooling`) requires prioritizing condition order

Current observations and environment feedback always override this skill.