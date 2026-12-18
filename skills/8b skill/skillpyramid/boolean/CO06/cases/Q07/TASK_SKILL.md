# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file path by evaluating directory structure and filename patterns against priority rules.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. If none, check if filename ends with `.py` (condition f)

## Retrieved Lessons
- Uses priority order of payments directory, tests directory, generated/v2/models directories, and filename suffix for team determination
- Conditions must be evaluated in exact sequence: a → b → c/d/e → f

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
  - If yes → select `@example/payments`
- Else, check if path starts with `sdk/tests/`:
  - If yes → select `@example/quality`
- Else, check if any directory component is `generated`, `v2`, or `models`:
  - If yes → select `@example/sdk-tooling`
- Else, check if filename ends with `.py`:
  - If yes → select `@example/core`

## Cautions
- Conditions must be evaluated in exact priority order
- Ensure path splitting correctly identifies directory components
- Filename suffix check is only used when all previous conditions fail
- Do not apply multiple conditions simultaneously

Current observations and environment feedback always override this skill.