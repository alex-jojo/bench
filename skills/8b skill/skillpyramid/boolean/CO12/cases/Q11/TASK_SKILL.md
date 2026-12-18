# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into teams based on directory structure and filename patterns, prioritizing payments directories, tests paths, and generated/v2/models + .py files.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
2. If not, check if path starts with `sdk/tests/` → @example/quality
3. If not, check for `generated`, `v2`, or `models` directories **and** `.py` filename → @example/core
4. Default to @example/sdk-tooling if none apply

## Retrieved Lessons
- Prioritize payments directories (sdk/src/payments/ or sdk/tests/payments/) for @example/payments
- Assign @example/quality to all files in sdk/tests/ directories
- Use @example/core for files in generated/v2/models directories with .py filenames
- Default to @example/sdk-tooling for all other cases

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check if any directory component is `generated`, `v2`, or `models` **and** filename ends with `.py` → if yes, select @example/core
- If none of the above, select @example/sdk-tooling

## Cautions
- Conditions must be evaluated in order; payments directories take priority over tests paths
- .ts files do not trigger .py-specific rules unless the file ends with .py
- Do not assume file content or business logic, only use path patterns
- The filename extension must match exactly (e.g., .py, .ts, .test.ts)

Current observations and environment feedback always override this skill.