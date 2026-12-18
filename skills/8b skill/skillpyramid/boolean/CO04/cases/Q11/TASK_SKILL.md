# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating conditions in order of priority.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for any directory components `generated`, `v2`, or `models` (conditions c/d/e).
4. If none of the above, use the default label.

## Retrieved Lessons
- **Condition b (sdk/tests/)**: Paths starting with `sdk/tests/` map to `@example/sdk-tooling` unless overridden by higher-priority conditions. 
- **Condition d (v2)**: While `v2` directories typically map to `@example/sdk-tooling`, they do not override condition b when both are present. 
- **Condition a (payments)**: Paths under `sdk/tests/payments/` or `sdk/src/payments/` map to `@example/payments` and override other conditions. 
- **Condition c/d/e**: Directories like `generated`, `v2`, or `models` map to `@example/sdk-tooling` only if no higher-priority conditions apply.

## Execution Checklist
- **Check condition a**: Is the directory after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - If yes → `@example/payments` (highest priority).  
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → `@example/sdk-tooling` (second priority).  
- **Check condition c/d/e**: Are any of the directories `generated`, `v2`, or `models` present?  
  - If yes → `@example/sdk-tooling` (third priority).  
- **Default**: If none of the above → `@example/core` (fallback).  

## Cautions
- Conditions are evaluated in strict order; higher-priority conditions override lower ones.  
- Ensure no conflicting conditions (e.g., `v2` in a `sdk/tests/` path) are overlooked.  
- The presence of `v2` alone does not override `sdk/tests/` unless explicitly stated by the repository's CODEOWNERS policy.  

Current observations and environment feedback always override this skill.