# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into teams: @example/core, @example/payments, @example/quality, or @example/sdk-tooling based on path patterns.

## Possible Strategies
1. Check if path matches payments directory (sdk/src/payments/ or sdk/tests/payments/) → @example/payments
2. If not, check if path starts with sdk/tests/ → @example/quality
3. If not, check for generated/v2/models directories **and** .py files → @example/core
4. Default to @example/sdk-tooling

## Retrieved Lessons
- Prioritize payments directories (sdk/src/payments/ or sdk/tests/payments/) over tests paths and generated/v2/models patterns
- Generated/v2/models patterns only apply to .py files (not .ts)
- Maintain strict condition evaluation order: a > b > c/d/e + f

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check if path contains `generated`, `v2`, or `models` directories **and** filename ends with `.py` → if yes, select @example/core
- If none of the above, select @example/sdk-tooling

## Cautions
- .ts files require explicit generated/v2/models checks (since condition f only applies to .py)
- Do not assume file content or business logic
- Conditions must be evaluated in strict order (a > b > c/d/e + f)

Current observations and environment feedback always override this skill.