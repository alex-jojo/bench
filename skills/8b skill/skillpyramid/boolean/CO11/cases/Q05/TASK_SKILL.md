# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by analyzing the path against specific directory structure rules and file extensions.

## Possible Strategies
1. Check if the path matches payment-specific structure (sdk/src/payments or sdk/tests/payments)
2. Verify if the path starts with sdk/tests/ directory
3. Detect presence of generated/v2/models directories at any depth
4. Confirm if the file has a .py extension
5. Use @example/sdk-tooling as default if no conditions match

## Retrieved Lessons
- Paths containing 'v2' or 'models' directories map to @example/core
- Test paths (starting with sdk/tests/) are owned by @example/quality
- Payment-specific directories (payments) are owned by @example/payments
- Default ownership is @example/sdk-tooling when no conditions match

## Execution Checklist
- Split the path into directory components
- Check if the path matches payment-specific structure (a)
- Verify if the path starts with sdk/tests/ (b)
- Detect presence of generated/v2/models directories (c/d/e)
- Confirm file extension (f)
- Apply first matching condition or use default

## Cautions
- Conditions must be evaluated in exact priority order
- Generated directories can appear at any depth in the path
- File extensions are only checked if prior conditions fail
- Test paths override other conditions due to higher priority

Current observations and environment feedback always override this skill.