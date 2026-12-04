# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a monorepo based on path structure and predefined conditions.

## Possible Strategies
Evaluate path components in order of priority: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c, d, e)
4. Use fallback to `@example/core` if no conditions match

## Retrieved Lessons
- **payments-path-rule**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are unambiguously assigned to `@example/payments` and override all other conditions.
- **CO-co04-h19**: Paths under `sdk/tests/` (condition b) map to `@example/sdk-tooling` unless deeper conditions override.
- **CO-co04-h18**: Paths containing `v2` or `models` directories (conditions d/e) map to `@example/sdk-tooling` when no higher-priority conditions apply.
- **CO-co04-h17**: The presence of `v2` and `.py` files maps to `@example/sdk-tooling`, suggesting similar logic applies to other file types in these directories.

## Execution Checklist
1. Split path into components: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`
2. Check condition a: Directory after `sdk/src/` is `orders` (not `payments`) → ❌ False
3. Check condition b: Path starts with `sdk/src/` (not `sdk/tests/`) → ❌ False
4. Check for conditions c/d/e:
   - `v2` is present in the path → ✅ True (condition d)
5. Apply first matching condition: 
   - Since conditions a and b are false, and condition d is true → Assign `@example/sdk-tooling`

## Cautions
- Strictly follow evaluation order (a → b → c/d/e). Earlier conditions override later ones.
- The default `@example/core` is not explicitly defined in rules but implied when all conditions fail.
- TypeScript files (.ts) may not trigger Python-specific rules (condition f), but conditions c/d/e still apply.
- Avoid assuming `@example/quality` for paths with `v2`/`models` unless explicitly stated.

Current observations and environment feedback always override this skill.