# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path conditions and CODEOWNERS policy using prioritized evaluation of directory structure and filename patterns.

## Possible Strategies
1. Check if path matches sdk/src/payments/ or sdk/tests/payments/ (payments team)
2. Check if path starts with sdk/tests/ (quality team)
3. Check for generated/v2/models directories (sdk-tooling team)
4. Default to core team if none apply

## Retrieved Lessons
- Prioritize payments directory check (condition a) over test path checks (condition b)
- Evaluate condition a using payments-directory-check skill first
- If condition a fails, check if path starts with sdk/tests/ (condition b)
- If neither a nor b apply, evaluate generated/v2/models directories (conditions c/d/e)
- Default to @example/core if all conditions fail

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → if yes, return @example/payments
- If not, check if path starts with sdk/tests/ → if yes, return @example/quality
- If neither, check for directories named generated, v2, or models at any depth → if found, return @example/sdk-tooling
- If none of the above, return @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- Default case handles unexpected paths not matching any conditions
- Ensure payments-directory-check is used before evaluating other conditions
- Do not apply multiple conditions simultaneously

Current observations and environment feedback always override this skill.