# File Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on path conditions in a prioritized order: payments directory, tests directory, generated/v2/models directories, and filename suffix.

## Possible Strategies
1. Split the file path into components
2. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`). If yes, assign to `@example/payments`
3. Else, check if the path starts with `sdk/tests/` (condition **b**). If yes, assign to `@example/quality`
4. Else, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**). If yes, assign to `@example/sdk-tooling`
5. Else, if the filename ends with `.py` (condition **f**), assign to `@example/core`

## Retrieved Lessons
- Apply priority-based condition checking with explicit mapping to team labels
- Conditions must be evaluated in strict order
- Filename suffix check (f) is only used when no other conditions apply
- Directory components for c/d/e can appear at any depth in the path

## Execution Checklist
Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`  
Else, check if path starts with `sdk/tests/` → if yes, select `@example/quality`  
Else, check if any directory component is `generated`, `v2`, or `models` → if yes, select `@example/sdk-tooling`  
Else, check if filename ends with `.py` → if yes, select `@example/core`  
Else, select default team (but this should never occur with valid paths)

## Cautions
Conditions must be evaluated in strict order. The filename suffix check (f) is only used when no other conditions apply. Directory components for c/d/e can appear at any depth in the path. Current observations and environment feedback always override this skill.