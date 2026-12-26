# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on CODEOWNERS policy rules

## Possible Strategies
Evaluate path components against prioritized conditions in this order:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if path starts with `sdk/tests/`
3. Check for presence of `generated`, `v2`, or `models` directories at any depth
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- From `hierarchical-path-to-team-assignment`: Evaluation order is strictly hierarchical (a > b > c/d/e > f)
- From `CO-co11-h10`: Paths starting with `sdk/tests/` map to `@example/quality` even if they contain `models` or `v2`
- From `CO-co11-h17`: Presence of `v2`/`models` with `.py` files maps to `@example/core`, but this only applies when condition b is false

## Execution Checklist
1. Split path into components: `sdk/tests/orders/v1/custom/models/dispatch.test.ts`
2. Check condition a: Directory after `sdk/tests/` is `orders` (not `payments`) → false
3. Check condition b: Path starts with `sdk/tests/` → true
4. Assign `@example/quality` based on condition b (no further checks needed)

## Cautions
- Evaluation order is strictly hierarchical: higher priority conditions override lower ones
- Default to `@example/core` only when no conditions match
- Do not evaluate later conditions if an earlier condition matches
- File extension (`.test.ts`) does not affect evaluation in this case

Current observations and environment feedback always override this skill.