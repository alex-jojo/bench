# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into CODEOWNERS teams using directory structure rules and fallback logic.

## Possible Strategies
1. Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership.
2. Prioritize conditions in sequence with fallback to default.
3. Use directory depth and presence of specific components (generated, v2, models) to override default mappings.

## Retrieved Lessons
- **CO-co12-h19**: Files containing `generated`, `v2`, or `models` at any depth map to `@example/core`, overriding `@example/sdk-tooling`.
- **CO-co12-h17**: Presence of `models` directory takes precedence over `payments` directory in path evaluation.
- **CO-co12-h12**: Paths starting with `sdk/tests/` default to `@example/quality` unless overridden by `generated`, `v2`, or `models`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - If true, assign `@example/payments`.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If true, proceed to check for `generated`, `v2`, or `models` (conditions c/d/e).

3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - If true, assign `@example/core`.

4. **Default**: If none of the above conditions apply, assign `@example/quality`.

## Cautions
- Strictly follow condition evaluation order (a → b → c/d/e).
- Directory depth matters for conditions c/d/e (must be present at any level).
- Filename extensions (`.py`) are only relevant for specific cases not tested here.
- Conflicts between conditions (e.g., `sdk/tests/` with `models`) are resolved by prioritizing `generated`, `v2`, or `models`.

Current observations and environment feedback always override this skill.