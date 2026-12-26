# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four code ownership teams based on repository-specific path interpretation rules.

## Possible Strategies
Evaluate path components in order of priority: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **CO-co12-h19**: Files containing `generated`, `v2`, or `models` directories map to `@example/core` regardless of other conditions
- **CO-co12-h08**: `v2` directories in `sdk/tests/` map to `@example/core`, suggesting symmetric application to `sdk/src/`
- **CO-co12-h02**: `.py` files not meeting a/b map to `@example/sdk-tooling`, but this is overridden by c/d/e conditions

## Execution Checklist
1. Split path into components: `sdk/src/orders/v2/custom/codecs/dispatch_codec.py`
2. Check condition a: 
   - Directory after `sdk/src/` is `orders` (not `payments`) → ❌
3. Check condition b: 
   - Path starts with `sdk/src/` (not `sdk/tests/`) → ❌
4. Check conditions c/d/e: 
   - Contains `v2` directory → ✅ (condition d)
5. Apply rule for c/d/e: 
   - Presence of `v2` maps to `@example/core` (per CO-co12-h19)

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c/d/e)
- `v2` directories override `.py` file type for team assignment
- Default to `@example/core` only when no conditions apply

Current observations and environment feedback always override this skill.