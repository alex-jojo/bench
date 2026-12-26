# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve code ownership for files in a repository using structured path analysis and condition prioritization.

## Possible Strategies
Evaluate file paths against three ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c, d, e)

## Retrieved Lessons
- **CO-co12-h12**: Paths starting with `sdk/tests/` are assigned to `@example/quality` even if they contain `models` (e.g., `sdk/tests/orders/v1/custom/models/test_dispatch.py`)
- **CO-co12-h10**: Paths starting with `sdk/tests/` may be assigned to `@example/sdk-tooling` if they lack `models`, `generated`, or `v2` (e.g., `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`)
- **CO-co12-h17**: Paths starting with `sdk/tests/` and containing `models` are explicitly assigned to `@example/quality`

## Execution Checklist
1. Split the file path on `/` and identify the directory components
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`:
   - If true, assign `@example/payments`
3. Check if the path starts with `sdk/tests/`:
   - If true, assign `@example/quality` (even if `models` is present)
4. If neither condition a nor b is true, check if any directory component is `generated`, `v2`, or `models`:
   - If true, assign `@example/sdk-tooling`
5. If none of the above conditions are met, default to `@example/core`

## Cautions
- Condition b (`sdk/tests/`) takes precedence over other conditions
- The presence of `models` in the path does not override condition b
- Avoid assuming `@example/sdk-tooling` for `sdk/tests/` paths without explicit evidence

Current observations and environment feedback always override this skill.