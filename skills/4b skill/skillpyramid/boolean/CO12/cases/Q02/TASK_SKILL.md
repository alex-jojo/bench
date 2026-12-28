# Determine Codeowner by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path based on directory structure and filename patterns according to the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against prioritized conditions: 
1. Check if the path starts with `sdk/tests/` (condition b) 
2. Check for `generated`, `v2`, or `models` directories (conditions c/d/e) 
3. Check if the filename ends with `.py` (condition f) 
4. Default to `@example/core` if no conditions are met

## Retrieved Lessons
- Condition b (path starts with `sdk/tests/`) maps to `@example/quality` and overrides other conditions when true
- Condition e (directory contains `models`) can conflict with condition b but is only evaluated if condition b is false
- Filename extensions like `.py` may override condition b in specific cases, but this is not applicable here

## Execution Checklist
1. Check if path starts with `sdk/tests/`:
   - This path does: `sdk/tests/orders/...` → condition b is true
2. Verify no higher-priority conditions override:
   - No `payments` directory after `sdk/tests/` (condition a is false)
   - No `generated`, `v2`, or `models` directories at higher priority (conditions c/d/e are not checked here)
3. Confirm filename does not end with `.py`:
   - Filename is `.test.ts` → condition f is false
4. Apply condition b result:
   - Path starts with `sdk/tests/` → team is `@example/quality`

## Cautions
- Condition b takes precedence over conditions a, c, d, and e
- Filename extensions may override condition b in specific cases (e.g., `.py` files)
- Always verify that no higher-priority conditions are met before applying lower-priority ones
- The default team (`@example/core`) is only used when none of the conditions are met

Current observations and environment feedback always override this skill.