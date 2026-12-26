# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a monorepo using hierarchical path evaluation, prioritizing specific directory patterns and file types.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → assign to @example/payments
2. If path starts with `sdk/tests/` (condition b) and contains `.py` (condition f) → assign to @example/core
3. If path contains `generated`, `v2`, or `models` (conditions c/d/e) and ends with `.py` (condition f) → assign to @example/core
4. Default to @example/core for all other cases

## Retrieved Lessons
- From `hierarchical-path-team-assignment`: Condition a (payments module) takes precedence over other conditions
- From `CO-co07-h18`: Files with `generated` and `.py` map to @example/core
- From `CO-co07-h17`: `sdk/src/` paths without condition a should default to @example/core unless other conditions apply

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`
2. Check condition a: Directory after `sdk/src/` is `orders` (not `payments`) → ❌
3. Check condition b: Path starts with `sdk/src/` (not `sdk/tests/`) → ❌
4. Check conditions c/d/e: No `generated`, `v2`, or `models` directories present → ❌
5. Check condition f: Filename ends with `.ts` (not `.py`) → ❌
6. Default to @example/core as no conditions match

## Cautions
- Strictly follow condition order: a > b > (c/d/e)
- Default to @example/core only when all conditions fail
- `.ts` files are not covered by condition f (which requires `.py`)

Current observations and environment feedback always override this skill.