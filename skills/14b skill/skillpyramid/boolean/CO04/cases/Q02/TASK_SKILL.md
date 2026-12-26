# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify files into code-ownership teams based on path structure and CODEOWNERS policy

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e+f) and map to team labels, defaulting to core if no conditions match

## Retrieved Lessons
- CO-co04-h19: Files in `sdk/tests/` with `.py` extensions map to `@example/sdk-tooling`
- CO-co04-h10: Directories immediately after `sdk/src/` or `sdk/tests/` named `payments` map to `@example/payments`
- CO-co04-h03: Paths starting with `sdk/tests/` default to `@example/quality` unless overridden
- CO-co04-h18: Paths with `models` but not `.py` extensions should not be labeled `@example/quality`
- CO-co04-h02: Unmatched paths default to `@example/core`

## Execution Checklist
1. Split path into components: `["sdk", "src", "orders", "v1", "custom", "models", "dispatch.ts"]`
2. Check condition a: Is the directory immediately after `sdk/src/` exactly `payments`? ❌ (`orders` instead)
3. Check condition b: Does path start with `sdk/tests/`? ❌ (`sdk/src/` instead)
4. Check condition c/d/e: Does any directory component equal `generated`, `v2`, or `models`? ✅ (`models` exists)
5. Check condition f: Does filename end with `.py`? ❌ (`dispatch.ts` instead)
6. Since (c/d/e AND f) is false, evaluate default: `@example/core`

## Cautions
- Strictly follow evaluation order (a > b > c/d/e+f)
- Only apply `@example/payments` when `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`
- Never label files with `models` but non-`.py` extensions as `@example/quality`
- Default to `@example/core` only when all conditions fail

Current observations and environment feedback always override this skill.