# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK file ownership using directory structure and filename patterns per CODEOWNERS policy.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (payments team)
2. Check if path starts with `sdk/tests/` (quality team)
3. Check for `generated`, `v2`, or `models` directories (sdk-tooling team)
4. Default to quality team if no conditions match

## Retrieved Lessons
- Use strict order: payments > tests prefix > tooling directories > default
- Directory components like `v2` at any depth trigger sdk-tooling
- Filename extensions (`.ts`, `.py`) are irrelevant to ownership

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- Check if path starts with `sdk/tests/` → if yes, select @example/quality
- Check if any directory component is `generated`, `v2`, or `models` → if yes, select @example/sdk-tooling
- If none of the above, select @example/quality

## Cautions
- Assumes standard SDK directory structure
- Custom layouts may require adjustments
- Conditions are evaluated in strict order - earlier conditions take precedence

Current observations and environment feedback always override this skill.