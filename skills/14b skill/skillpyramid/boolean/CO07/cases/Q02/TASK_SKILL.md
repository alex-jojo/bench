# Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on CODEOWNERS policy rules, prioritizing specific conditions in order.

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (maps to @example/payments)
2. Check if the path starts with `sdk/tests/` (maps to @example/quality)
3. Check if the path contains `generated`, `v2`, or `models` at any depth AND ends with `.py` (maps to @example/sdk-tooling)
4. Default to @example/core

## Retrieved Lessons
- **sdk-path-to-payments-team**: Unconditionally maps paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to @example/payments.
- **CO-co07-h05**: If a path contains `generated` at any depth and ends with `.py`, it maps to @example/payments.
- **CO-co07-h02**: Paths starting with `sdk/tests/` map to @example/quality.
- **CO-co07-h03**: Paths starting with `sdk/tests/` and ending with `.py` map to @example/payments.

## Execution Checklist
1. **Check for payments module**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign @example/payments.
2. **Check for test files**: If the path starts with `sdk/tests/`, assign @example/quality.
3. **Check for generated files**: If the path contains `generated`, `v2`, or `models` at any depth AND ends with `.py`, assign @example/sdk-tooling.
4. **Default assignment**: If none of the above conditions are met, assign @example/core.

## Cautions
- The presence of `generated` in the path may require careful evaluation to avoid conflicting mappings.
- Test files ending with `.py` may require special handling depending on the directory structure.
- The default team assignment (@example/core) should only be used when no other conditions apply.
- Ensure the order of condition evaluation is strictly followed to avoid incorrect mappings.

Current observations and environment feedback always override this skill.