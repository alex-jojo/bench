# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into @example/payments, @example/quality, @example/sdk-tooling, or @example/core based on path patterns with priority rules.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
3. If not, check if path starts with `sdk/tests/` (condition b) → @example/quality
4. If not, check for `generated`, `v2`, or `models` directories **and** filename ends with .py (conditions c/d/e + f) → @example/core
5. Default to @example/sdk-tooling if none match

## Retrieved Lessons
- Prioritize payments directories (a) > tests paths (b) > generated/v2/models + .py (c/d/e + f) > default
- Verify directory components at all depths for c/d/e
- Treat .py as final fallback when no other conditions match

## Execution Checklist
- Split path into components and identify filename
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check if any directory component is `generated`, `v2`, or `models` **and** filename ends with .py → if yes, select @example/core
- If none match, select @example/sdk-tooling

## Cautions
- Maintain strict priority order for conditions
- Verify directory components at all depths for generated/v2/models
- Do not assume file content or business logic
- .py filename is only relevant when no other conditions match

Current observations and environment feedback always override this skill.