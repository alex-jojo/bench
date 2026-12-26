# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on a strict evaluation order of conditions (a-f) defined in the CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, scan for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. If not, check if the filename ends with `.py` (condition f)
5. If none apply, use the default team assignment

## Retrieved Lessons
- From **CO-co01-h19**: Paths starting with `sdk/tests/` map to `@example/quality`, even if they contain "orders" or "codecs" subdirectories.
- From **CO-co01-h06**: Confirmed that `sdk/tests/` paths map to `@example/quality` (e.g., `sdk/tests/orders/v2/...` was correctly labeled quality).
- From **CO-co01-h10**: Conditions require exact matches (e.g., `c AND d` for quality, `e AND f` for sdk-tooling), but condition b alone maps to quality.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes → `@example/payments`  
   - If no → proceed to condition b

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes → `@example/quality`  
   - If no → proceed to conditions c/d/e

3. **Check conditions c/d/e**: Does any directory component contain `generated`, `v2`, or `models` at any depth?  
   - If `generated` and `v2` both present → `@example/quality`  
   - If `models` and filename ends with `.py` → `@example/sdk-tooling`  
   - If none → proceed to condition f

4. **Check condition f**: Does the filename end with `.py`?  
   - If yes → `@example/core`  
   - If no → default to `@example/core`

## Cautions
- Do not assume that `generated` alone maps to quality; must be paired with `v2`.
- Do not apply `models` + `.py` rule unless both are explicitly present.
- Condition b (`sdk/tests/`) takes precedence over other conditions and directly maps to `@example/quality`.

Current observations and environment feedback always override this skill.