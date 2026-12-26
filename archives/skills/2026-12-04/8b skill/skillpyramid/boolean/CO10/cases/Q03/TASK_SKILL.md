# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation for CODEOWNERS policy compliance.

## Possible Strategies
Evaluate the file path against these prioritized conditions:
1. **Condition a**: Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (payments directory)
2. **Condition b**: Check if path starts with `sdk/tests/` (test directory)
3. **Conditions c/d/e**: Check for `generated`, `v2`, or `models` directories at any depth
4. **Condition f**: Check if filename ends with `.py` (default to @example/core if no higher-priority conditions apply)

## Retrieved Lessons
- Paths with `sdk/src/payments/` or `sdk/tests/payments/` directories map to @example/payments (CO-co10-h08)
- Test directories (`sdk/tests/`) map to @example/quality (co-co10-h14)
- Generated/v2/models directories at any depth map to @example/sdk-tooling (co-co10-h14)
- Default to @example/core for unclassified paths (CO-co10-h08)

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, return @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, return @example/quality
- If not, check for `generated`, `v2`, or `models` directories at any depth → if found, return @example/sdk-tooling
- If none of the above, check if filename ends with `.py` → if yes, return @example/core

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e > f)
- Generated/v2/models directories apply at any depth in the path
- Filename pattern only applies when all other conditions fail
- Do not override condition a with nested payments directories

Current observations and environment feedback always override this skill.