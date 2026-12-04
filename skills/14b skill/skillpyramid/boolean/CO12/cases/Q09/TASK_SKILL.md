# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four teams: @example/payments, @example/quality, @example/sdk-tooling, or @example/core based on directory structure and file extensions.

## Possible Strategies
1. Prioritize paths starting with `sdk/tests/` and containing `generated`, `v2`, or `models` for @example/core.
2. If the path starts with `sdk/src/` or `sdk/tests/` and the immediate directory is `payments`, assign to @example/payments unless overridden by generated/test infrastructure.
3. For paths starting with `sdk/tests/` without generated/test infrastructure, default to @example/sdk-tooling.
4. If none of the above conditions apply, default to @example/quality.

## Retrieved Lessons
- **CO-co12-h08**: Confirmed that `sdk/tests/payments/v2/generated/models/test_refund.py` maps to @example/core, overriding the `payments` directory rule.
- **CO-co12-h17**: Demonstrated that the presence of `models` directory overrides the `payments` directory in `sdk/tests/`.
- **CO-co12-h05**: Established that `generated`/`v2`/`models` in `sdk/tests/payments/` paths map to @example/core.

## Execution Checklist
1. **Check for generated, v2, or models directories** at any depth in the path:
   - If present and the path starts with `sdk/tests/`, assign to **@example/core**.
2. **Check if the path starts with `sdk/src/` or `sdk/tests/`** and the immediate directory is `payments`:
   - If true and no generated/v2/models directories are present, assign to **@example/payments**.
3. **If the path starts with `sdk/tests/`** but no generated/v2/models directories are present, assign to **@example/sdk-tooling**.
4. **Default to @example/quality** if none of the above conditions are met.

## Cautions
- Always check for generated/v2/models directories in `sdk/tests/` paths before applying the `payments` rule.
- The presence of `.py` files does not override the `generated/v2/models` rule for `sdk/tests/` paths.
- Ensure the evaluation order is: generated/v2/models > payments > sdk/tests/ > default.

Current observations and environment feedback always override this skill.