# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a code repository using path-based rules and historical examples

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and models-based) to determine ownership, defaulting to general team if none apply

## Retrieved Lessons
- From CO-co06-h16: When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` immediately
- From CO-co06-h20: Files in `sdk/src/` with `models` directory and `.py` extension map to `@example/core`
- From CO-co06-h04: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/custom/models/dispatch.ts`
2. Check condition a: Directory after `sdk/src/` is `orders` (not `payments`) → ❌
3. Check condition b: Path starts with `sdk/tests/` → ❌
4. Check for models/generation/v2 directories: `models` is present at depth 5 → ✅
5. Apply default: Since condition a and b are false, and the path contains `models` but not in `payments` directory, map to `@example/core` based on CO-co06-h20 pattern

## Cautions
- Default team assignment lacks explicit documentation
- Condition evaluation order is critical (a → b → models-based)
- File extension (.ts) may affect condition evaluation (`.py` is explicitly mentioned in rules)
- Historical example CO-co06-h12 suggests `v2` might map to `@example/payments` but this contradicts other rules

Current observations and environment feedback always override this skill.