# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path using a prioritized set of conditions, ensuring consistent ownership assignment across the codebase.

## Possible Strategies
Evaluate path components in strict hierarchical order: 
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Check if filename ends with `.py` (condition f)
5. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co06-h01** confirms that paths satisfying condition a (immediate `payments` directory) map to `@example/payments`, regardless of deeper components.
- **hierarchical-path-evaluation** establishes strict evaluation order (a > b > c/d/e > f) and defines fallback to `@example/core` when no conditions match.
- **CO-co06-h08** clarifies that `sdk/tests/` paths map to `@example/core` unless overridden by condition a.

## Execution Checklist
1. Split path into components: `["sdk", "src", "orders", "v1", "custom", "codecs", "dispatch_codec.ts"]`
2. Check condition a: Does path start with `sdk/src/payments/` or `sdk/tests/payments/`? ❌ No
3. Check condition b: Does path start with `sdk/tests/`? ❌ No
4. Check conditions c/d/e: Are any components `generated`, `v2`, or `models`? ❌ No
5. Check condition f: Does filename end with `.py`? ❌ No
6. Apply default: Assign to `@example/core`

## Cautions
- Default assignment to `@example/core` assumes no explicit policy overrides exist for non-matching paths.
- Condition evaluation order is critical; earlier conditions take precedence over later ones.
- `v1` in the path does not satisfy any condition (only `v2` is relevant).

Current observations and environment feedback always override this skill.