# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership label to SDK files based on directory structure and filename patterns per CODEOWNERS policy.

## Possible Strategies
1. Split the file path into components and evaluate ownership rules in order
2. Check for payments directory (sdk/src/payments/ or sdk/tests/payments/) first
3. Verify test paths (sdk/tests/) second
4. Check for tooling directories (generated, v2, models) third
5. Default to quality if no conditions match

## Retrieved Lessons
- The payments directory takes precedence over other conditions
- Test paths (sdk/tests/) are explicitly assigned to quality
- Generated/v2/models directories indicate tooling ownership
- Filename extensions (.py) do not affect ownership decisions

## Execution Checklist
- Split the path into components using `/` as delimiter
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (payments directory)
- If payments directory found, assign to @example/payments
- If not, check if path starts with `sdk/tests/` (test paths)
- If test paths found, assign to @example/quality
- If not, check for presence of `generated`, `v2`, or `models` directories at any depth (tooling directories)
- If tooling directories found, assign to @example/sdk-tooling
- If none of the above, assign to @example/quality by default

## Cautions
- Conditions must be evaluated in strict order: payments > tests > tooling > default
- Generated directories may appear at any depth in the path
- Filename extensions like .py are irrelevant to ownership decisions
- Always verify the full path structure before applying rules

Current observations and environment feedback always override this skill.