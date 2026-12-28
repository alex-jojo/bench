# codeowners-determine-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy, prioritizing directory structure over filename extensions or other conditions.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e in order. Condition a (payments directory after sdk/src/) takes precedence over other conditions. If none apply, use the default team.

## Retrieved Lessons
- **CO-co10-h20**: Condition a (payments directory after sdk/src/) directly maps to `@example/payments` without needing to evaluate other conditions.
- **CO-co10-h12**: Condition a takes precedence over other directories like `v2`, `generated`, or `models`.
- **CO-co10-h13**: Generated directories do not override condition a when the path starts with `sdk/src/payments/`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/`?  
   - Yes: Team is `@example/payments`.  
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - No.  
3. **Check conditions c, d, e**: Are there directories `generated`, `v2`, or `models` at any depth?  
   - Yes (`generated`), but condition a already applies.  
4. **Default**: If none of the conditions apply, use `@example/core`.  

## Cautions
- Conditions are evaluated in strict order.  
- Filename extensions (like `.ts`) do not override directory structure unless specified in the rules.  
- The presence of `generated`, `v2`, or `models` directories does not override condition a if the path starts with `sdk/src/payments/`.  
- Always prioritize `payments` when the path begins with `sdk/src/payments/`, regardless of subsequent directories or filenames.  

Current observations and environment feedback always override this skill.