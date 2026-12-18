# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to teams based on directory and filename patterns, prioritizing payments directories, tests paths, and generated/v2/models + .py files for @example/core.

## Possible Strategies
1. Check if path matches payments directory rule (a) → @example/payments
2. If not, check if path starts with sdk/tests/ (b) → @example/quality
3. If not, check for generated/v2/models directories (c/d/e) with .py files (f) → @example/core
4. Default to @example/sdk-tooling

## Retrieved Lessons
- Prioritize payments directories (sdk/src/payments/ or sdk/tests/payments/) over tests paths or other patterns
- Treat .ts files as non-.py files, so generated/v2/models directories without .py files don't trigger core ownership
- Maintain strict condition evaluation order even if multiple patterns match

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
  - If true → select @example/payments
- If not, check if path starts with `sdk/tests/` (condition b)
  - If true → select @example/quality
- If not, check if path contains `generated`, `v2`, or `models` directories **and** filename ends with .py (conditions c/d/e + f)
  - If true → select @example/core
- If none match → select @example/sdk-tooling

## Cautions
- Do not apply .py file rules to .ts files
- Always evaluate conditions in strict order even if multiple patterns match
- The presence of v2/models directories alone does not override payments directory priority
- Ensure filename extensions are explicitly checked for .py files

Current observations and environment feedback always override this skill.