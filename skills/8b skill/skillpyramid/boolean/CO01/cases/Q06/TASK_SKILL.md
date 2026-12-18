# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path structure using CODEOWNERS policy rules.

## Possible Strategies
1. Check if path matches payments module (sdk/src/payments/ or sdk/tests/payments/)
2. Check if path is a test file (sdk/tests/)
3. Check for generated/v2/models directories at any depth
4. Default to core team if no conditions match

## Retrieved Lessons
- Payments paths (a) are explicitly mapped to @example/payments
- Test paths (b) are mapped to @example/quality
- Generated/v2/models paths (c/d/e) with .py files are mapped to @example/sdk-tooling
- All other paths default to @example/core

## Execution Checklist
- Split the path by `/` to analyze components
- Check if the second directory after `sdk/` is exactly `payments` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If not, check for any directory components being `generated`, `v2`, or `models` (conditions c/d/e) and verify filename ends with `.py` (condition f)
- If none of the above, default to `@example/core`

## Cautions
- Default case requires explicit policy verification
- Directory checks are case-sensitive
- Filename extensions (f) are only relevant for conditions c/d/e
- Payments-specific paths override other conditions

Current observations and environment feedback always override this skill.