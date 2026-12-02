# Payments Team Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for files in the `sdk/tests/payments/` directory structure by evaluating the path against the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).  
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a).  
3. If neither condition is met, use the default team (`@example/core`).  

## Retrieved Lessons
- **payments-module-identifier**: Prioritizes `payments` directory immediately after `sdk/src/` or `sdk/tests/` for team assignment.  
- **CO-co11-h08**: Handles paths starting with `sdk/tests/payments/` by checking the immediate directory structure.  
- **CO-co11-h15**: Ensures `payments` directory is the immediate child of `sdk/src/` or `sdk/tests/` to avoid deeper directory overrides.  

## Execution Checklist
1. **Check the path**: `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`  
   - The directory immediately after `sdk/tests/` is `payments` → **Condition a is satisfied**.  
   - The path starts with `sdk/tests/` → **Condition b is also satisfied**.  
   - Since condition a is evaluated first, it takes precedence.  

2. **Verify conditions**:  
   - **Condition a**: `payments` is the immediate directory after `sdk/tests/` → **True**.  
   - **Condition b**: Path starts with `sdk/tests/` → **True**.  
   - **Condition c/d/e**: No `generated`, `v2`, or `models` directories in the path → **False**.  
   - **Condition f**: Filename ends with `.py` → **False**.  

3. **Assign team**:  
   - Since condition a is true, assign `@example/payments`.  

## Cautions
- **Order of evaluation**: Conditions are checked in order (a > b > c/d/e).  
- **Avoid deeper directories**: `v2`, `generated`, or `models` do not override condition a.  
- **Filename check**: `.py` files in `models` directories are handled by other rules but are not relevant here.  

Current observations and environment feedback always override this skill.