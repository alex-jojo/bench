# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate path components in strict order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if path starts with `sdk/tests/`
3. Check for presence of `generated`, `v2`, or `models` directories at any depth
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- From `hierarchical-path-to-team-assignment`: The core logic for evaluating path components in prioritized order
- From `CO-co11-h05`: Paths with `v2`/`models` in `sdk/src/` may require special team assignment
- From `CO-co11-h17`: Paths with `v2`/`models` and `.py` files should map to `@example/core` but this case has `.ts`

## Execution Checklist
1. Split path into components: `["sdk", "src", "orders", "v2", "custom", "models", "dispatch.ts"]`
2. Check condition a: Is directory immediately after `sdk/src/` exactly `payments`? 
   - `orders` ≠ `payments` → **False**
3. Check condition b: Does path start with `sdk/tests/`?
   - Starts with `sdk/src/` → **False**
4. Check conditions c/d/e: Are any directories `generated`, `v2`, or `models`?
   - Contains `v2` and `models` → **True**
   - Assign `@example/sdk-tooling` per prioritized rule
5. Final check: Does filename end with `.py`? 
   - Ends with `.ts` → **False** (no override needed)

## Cautions
- Strict evaluation order must be followed (a > b > c/d/e > f)
- TypeScript files (.ts) do not trigger Python-specific conditions
- Default to `@example/core` only when no conditions match

Current observations and environment feedback always override this skill.