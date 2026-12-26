# Payments Module Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for files in the `sdk/src/payments/` or `sdk/tests/payments/` directory structure by checking if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign team `@example/payments`.  
3. Ignore deeper directories like `v2`, `generated`, or `models` in this context.  

## Retrieved Lessons
- **payments-module-identifier**: Prioritizes the `payments` directory immediately after `sdk/src/` or `sdk/tests/` over deeper components like `v2` or `generated`.  
- **co-co11-h08**: Specifically handles paths starting with `sdk/tests/payments/` by checking the immediate directory structure.  

## Execution Checklist
- [ ] Verify the path starts with `sdk/tests/` or `sdk/src/`.  
- [ ] Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
- [ ] If condition a is true, assign `@example/payments`.  
- [ ] If condition a is false, check if the path starts with `sdk/tests/` (condition b).  
- [ ] If condition b is true, assign `@example/quality` unless overridden by condition a.  
- [ ] If none of the above, check for `generated`, `v2`, or `models` directories (conditions c, d, e).  
- [ ] Default to `@example/core` if no conditions apply.  

## Cautions
- Ensure the `payments` directory is immediately after `sdk/src/` or `sdk/tests/` and not nested deeper.  
- Avoid conflicts with other conditions like `generated` or `models` if condition a is already satisfied.  
- Current observations and environment feedback always override this skill.