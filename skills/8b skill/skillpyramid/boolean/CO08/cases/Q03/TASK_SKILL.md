# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on directory structure and filename patterns according to CODEOWNERS policy.

## Possible Strategies
1. Split the file path into components and identify the filename
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If yes, assign to @example/payments
3. If not, check for directory component `v2` (condition d)
   - If found, assign to @example/payments
4. If not, check for directory component `models` (condition e)
   - If found, assign to @example/quality
5. If not, check for directory component `generated` (condition c)
   - If found, assign to @example/sdk-tooling
6. If not, check if the path starts with `sdk/tests/` (condition b)
   - If yes, assign to @example/quality
7. Default to @example/core if none of the above conditions match

## Retrieved Lessons
- The team-ownership skill demonstrates that conditions must be evaluated in strict order, with earlier conditions overriding later ones
- The presence of `v2` directories overrides default behavior for payments team ownership
- Generated directories map to sdk-tooling team even if other conditions might apply

## Execution Checklist
- Split the path into components using `/` as delimiter
- Verify if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- Check for directory components `v2`, `models`, or `generated` at any depth
- Confirm filename ends with `.py` (condition f) only if all other conditions fail
- Apply the first matching condition from the ordered ruleset

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones
- Generated/v2/models directories affect ownership classification even if they appear deeper in the path
- Filename patterns are only used as a fallback when all directory conditions fail
- The presence of `v1` directories does not affect team ownership classification

Current observations and environment feedback always override this skill.