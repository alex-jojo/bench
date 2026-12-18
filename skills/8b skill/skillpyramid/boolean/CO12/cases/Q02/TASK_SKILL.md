# File Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on directory and filename patterns, prioritizing payments directories, tests paths, and generated/v2/models + .py files for @example/core.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) → @example/quality
2. If not, check if payments directory exists immediately after `sdk/src/` or `sdk/tests/` (condition a) → @example/payments
3. If not, check for presence of `generated`, `v2`, or `models` directories **and** filename ends with `.py` (conditions c/d/e + f) → @example/core
4. Default to @example/sdk-tooling

## Retrieved Lessons
- Prioritize payments directories (a) > tests paths (b) > generated/v2/models + .py (c/d/e + f) > default
- Maintain original order for non-conflicting cases
- Do not assume file content or business logic

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, select @example/quality
- Else, check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → if yes, select @example/payments
- Else, check if any directory component is `generated`, `v2`, or `models` **and** filename ends with `.py` → if yes, select @example/core
- Else, select @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict order
- Filename extensions only matter if path doesn't meet other conditions
- Current observations and environment feedback always override this skill