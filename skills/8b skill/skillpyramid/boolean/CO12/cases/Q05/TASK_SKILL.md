# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into @example/core, @example/payments, @example/quality, or @example/sdk-tooling based on path patterns with priority rules.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) → @example/quality
2. If not, check if payments directory exists immediately after sdk/src or sdk/tests (condition a) → @example/payments
3. If not, check for generated/v2/models directories or .py files (conditions c/d/e + f) → @example/core
4. Default to @example/sdk-tooling if none match

## Retrieved Lessons
- Prioritize payments directories (a) > tests paths (b) > generated/v2/models + .py (c/d/e + f) > default
- Maintain original order for non-conflicting cases
- Do not assume file content or business logic

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check if directory immediately after sdk/src or sdk/tests is exactly `payments` → if yes, select @example/payments
- If not, check for any directory named `generated`, `v2`, or `models` **and** filename ends with `.py` → if yes, select @example/core
- If none match, select @example/sdk-tooling as default

## Cautions
- Conditions must be evaluated in strict priority order
- Default applies only when all conditions fail
- Do not assume file content or business logic

Current observations and environment feedback always override this skill.