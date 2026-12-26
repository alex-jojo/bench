# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify a file path into one of four teams (`@example/core`, `@example/payments`, `@example/quality`, or `@example/sdk-tooling`) based on directory structure and naming conventions.

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → assign to `@example/payments`.
2. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) → assign to `@example/core`.
3. Check if the path starts with `sdk/tests/` and ends with `.py` (condition b + f) → assign to `@example/quality`.
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **generated-model-directory-core-assignment**: Assign paths with `generated`, `v2`, or `models` to `@example/core`, overriding other conditions.
- **CO-co12-h10**: Paths starting with `sdk/tests/` may map to `@example/sdk-tooling`, but this is overridden by `generated`, `v2`, or `models`.
- **CO-co12-h20**: If `generated` is present in `sdk/tests/` but not `v2` or `models`, default to `@example/quality`. This does not apply here since `v2` is present.
- **CO-co12-h12**: Paths starting with `sdk/tests/` should default to `@example/quality`, but this is overridden by `generated`, `v2`, or `models`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - For `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`: No → proceed.
2. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - Yes (`v2`, `generated`) → assign to `@example/core`.
3. **Check condition b + f**: Does the path start with `sdk/tests/` and end with `.py`?  
   - Yes, but overridden by step 2 → skip.

## Cautions
- Avoid assuming ownership based on file content (e.g., `.py` suffix) unless explicitly required by conditions.
- Prioritize `generated`, `v2`, or `models` directories (conditions c/d/e) over `sdk/tests/` (condition b) when both are present.
- Default to `@example/core` only if none of the above conditions apply.

Current observations and environment feedback always override this skill.