# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership under CODEOWNERS rules by evaluating path components against ordered conditions.

## Possible Strategies
Evaluate path components in order of priority: 
1. Check if the immediate directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c, d, e) and prioritize `@example/core` for these, even if filename doesn't end in `.py` (based on CO-co12-h19 feedback).
4. Default to `@example/core` if none of the above conditions are met.

## Retrieved Lessons
- CO-co12-h19: Files with `generated`, `v2`, or `models` directories (conditions c/d/e) are owned by `@example/core` even if they don't end in `.py`.
- CO-co12-h10: Files in `sdk/tests/` paths are owned by `@example/sdk-tooling` unless overridden by c/d/e.
- CO-co12-h08: `@example/core` takes precedence over `@example/payments` when c/d/e are present in `sdk/tests/` paths.

## Execution Checklist
1. **Parse the file path** into components.
2. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`? If yes, assign `@example/payments`.
3. **Check condition b**: Does the path start with `sdk/tests/`? If yes, check for c/d/e (generated, v2, models) at any depth. If found, assign `@example/core`; otherwise, assign `@example/sdk-tooling`.
4. **Check for c/d/e**: If any of `generated`, `v2`, or `models` appear in the path (at any depth), assign `@example/core` regardless of filename extension.
5. **Default**: If none of the above conditions apply, assign `@example/core`.

## Cautions
- Condition evaluation order is critical (a → b → c/d/e).
- The presence of `generated`, `v2`, or `models` (conditions c/d/e) overrides `@example/payments` and `@example/sdk-tooling` rules.
- File extensions (e.g., `.ts` vs `.py`) do not affect ownership for paths containing c/d/e.

Current observations and environment feedback always override this skill.