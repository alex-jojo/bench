# Team Determination for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by first checking for the `payments` directory under `sdk/src/` before checking the `sdk/tests/` prefix.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
3. If condition b is false, check for a directory component `generated` (condition c). If true, assign `@example/sdk-tooling`.
4. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co10-h03**: Assigns `@example/payments` if the path starts with `sdk/tests/payments/`.
- **CO-co10-h05**: Prioritizes `sdk/src/payments/` over `sdk/tests/` for team assignment.
- **CO-co10-h14**: Maps `sdk/tests/` paths to `@example/sdk-tooling` when no higher-priority conditions are met.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes, assign `@example/payments`.  
- **Else check condition b**: Does the path start with `sdk/tests/`?  
  - If yes, assign `@example/sdk-tooling`.  
- **Else check condition c**: Does the path contain a `generated` directory component?  
  - If yes, assign `@example/sdk-tooling`.  
- **Else default**: Assign `@example/core`.

## Cautions
- Conditions must be evaluated in strict order.  
- The default applies only when none of the conditions are met.  
- Ensure the path is parsed correctly for directory components.  
- File extensions (e.g., `.test.ts`) do not influence team determination.  

Current observations and environment feedback always override this skill.