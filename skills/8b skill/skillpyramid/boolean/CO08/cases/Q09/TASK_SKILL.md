# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label based on the file path's directory structure and CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) - assign to `@example/quality`.
2. If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) - assign to `@example/sdk-tooling`.
3. If none match, use the default label `@example/core`.

## Retrieved Lessons
- **payments-directory-check**: Prioritize checking for `payments` directories immediately after `sdk/src/` or `sdk/tests/` before evaluating other conditions.

## Execution Checklist
- **Check condition b first**: Does the path start with `sdk/tests/`?  
  - If yes → Label: `@example/quality`  
  - If no → Proceed to check for `generated`, `v2`, or `models` directories at any depth.  
- **Check for generated/v2/models directories**: Any occurrence of these directories in the path hierarchy?  
  - If yes → Label: `@example/sdk-tooling`  
  - If no → Use default label: `@example/core`

## Cautions
- Conditions are evaluated in strict order - earlier conditions take precedence.  
- The default label applies only when none of the conditions are met.  
- Directory components for `generated`, `v2`, or `models` must be checked at all depths, not just immediate parents.  

Current observations and environment feedback always override this skill.