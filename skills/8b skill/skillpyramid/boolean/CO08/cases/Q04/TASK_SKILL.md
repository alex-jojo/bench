# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on directory structure and filename patterns to assign to one of four teams: @example/payments, @example/quality, @example/sdk-tooling, or @example/core.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check for directory component `v2` (condition d)
3. If not, check for directory component `models` (condition e)
4. If not, check for directory component `generated` (condition c)
5. If not, check if the path starts with `sdk/tests/` (condition b)
6. Default to @example/core if none of the above conditions match

## Retrieved Lessons
- Use strict condition order evaluation as defined in the CODEOWNERS policy
- Prioritize directory structure analysis over filename patterns
- Handle special cases like `v2` directories that override default behavior

## Execution Checklist
- Parse the file path into directory components
- Check for payments directory immediately after sdk/src or sdk/tests
- Check if path starts with sdk/tests/
- Check for generated/v2/models directories at any depth
- Default to core if no conditions match

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Filename extensions (like .py) are not directly used for team assignment
- Special handling for `v2` directories that override default behavior

Current observations and environment feedback always override this skill.