# Determine SDK File Owner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team responsible for a file path in an SDK repository using CODEOWNERS rules, prioritizing immediate payments directories, test paths, and model/generated/v2 directories with Python files.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` to assign @example/payments
2. If the path starts with `sdk/tests/` and contains `models`, assign @example/quality
3. For paths containing `generated`, `v2`, or `models` directories and ending with `.py`, assign @example/sdk-tooling
4. Default to @example/core if none of the above conditions match

## Retrieved Lessons
- Immediate payments directory check takes precedence over all other conditions (check-immediate-payments-directory)
- Test paths with `models` directory should be assigned to @example/quality (CO-co10-h05)
- Generated/v2/models directories with Python files should be assigned to @example/sdk-tooling (CO-co10-h02)

## Execution Checklist
1. Split the file path on `/` to identify directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
   - If true, assign **@example/payments**
3. Else if the path starts with `sdk/tests/` and contains `models` directory component:
   - Assign **@example/quality**
4. Else if the path contains `generated`, `v2`, or `models` directories AND the filename ends with `.py`:
   - Assign **@example/sdk-tooling**
5. If none of the above conditions match:
   - Assign **@example/core**

## Cautions
- Condition 3 requires both directory match (generated/v2/models) and `.py` extension
- Default assignment may not align with all edge cases
- Team mappings depend on repository-specific CODEOWNERS configuration

Current observations and environment feedback always override this skill.