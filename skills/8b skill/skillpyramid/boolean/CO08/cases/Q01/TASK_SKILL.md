# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## Possible Strategies
1. Split the file path into components and evaluate against ordered conditions:
   - **Condition a**: Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate directory after `sdk/src/` or `sdk/tests/` is exactly `payments`)
   - **Condition b**: If not, check if the path starts with `sdk/tests/`
   - **Condition d**: If not, check for directory component `v2`
   - **Condition e**: If not, check for directory component `models`
   - **Condition c**: If not, check for directory component `generated`
   - **Default**: If none match, assign to @example/core

## Retrieved Lessons
- **team-ownership**: Use directory structure and filename patterns to determine ownership. Conditions are evaluated in strict order; earlier conditions override later ones. Special handling for `v2` directories that override default behavior.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → Assign to @example/payments  
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → Assign to @example/quality  
- **Check condition d**: Is `v2` present in any directory component?  
  - If yes → Assign to @example/payments  
- **Check condition e**: Is `models` present in any directory component?  
  - If yes → Assign to @example/quality  
- **Check condition c**: Is `generated` present in any directory component?  
  - If yes → Assign to @example/sdk-tooling  
- **Default**: If none of the above → Assign to @example/core

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones.  
- Filename extensions (like `.ts`) are not directly used for team assignment.  
- Special handling for `v2` directories that override default behavior.  
- Current observations and environment feedback always override this skill.