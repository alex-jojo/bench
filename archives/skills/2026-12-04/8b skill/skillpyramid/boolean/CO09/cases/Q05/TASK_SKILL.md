# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path by applying priority-based directory checks and filename patterns as defined in the CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. If not, check for `sdk/tests/` prefix (second priority)
3. If not, evaluate presence of `generated`, `v2`, or `models` directories at any depth
4. If none match, use filename ending with `.py` as default

## Retrieved Lessons
- Payments directory checks (condition a) must be evaluated first and override all other conditions
- Paths matching `sdk/src/payments/` or `sdk/tests/payments/` consistently map to `@example/payments`
- `v2` and `models` directories are only evaluated when payments directory condition is not met
- `.py` files default to `@example/core` only when no other conditions apply

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, return `@example/payments`
- If not, check if path starts with `sdk/tests/` → if yes, return `@example/quality`
- If not, check for any directory component being `generated`, `v2`, or `models` at any depth → if found, return `@example/sdk-tooling`
- If none match, check if filename ends with `.py` → if yes, return `@example/core`

## Cautions
- Always evaluate conditions in order of priority (a > b > c/d/e > f)
- Payments directory checks must be evaluated before any other directory conditions
- Do not consider deeper directories like `v2`, `generated`, or `models` when payments condition is satisfied
- Filename ending with `.py` is only used as default when no other conditions apply

Current observations and environment feedback always override this skill.