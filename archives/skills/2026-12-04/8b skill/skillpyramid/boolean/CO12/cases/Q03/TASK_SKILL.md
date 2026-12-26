# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file based on its path structure using prioritized conditions.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check conditions in strict order: 
   - Condition a: Is the path under `sdk/src/payments/` or `sdk/tests/payments/`?
   - Condition b: Does the path start with `sdk/tests/`?
   - Condition c/d/e: Does any directory component equal `generated`, `v2`, or `models`?
3. Assign team based on first matching condition
4. Use default rule if no conditions match

## Retrieved Lessons
- Prioritize directory structure over filename (condition a > b > c/d/e)
- Version directories (`v2`) trigger SDK tooling ownership
- Generated directories and model directories affect multiple conditions simultaneously

## Execution Checklist
- Split path into components: `sdk`, `src`, `orders`, `v2`, `custom`, `codecs`, `dispatch_codec.py`
- Check if any directory after `sdk/src/` is exactly `payments` → if yes, select `@example/payments`
- Check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- Check if any directory component is `generated`, `v2`, or `models` (found `v2`) → select `@example/sdk-tooling`
- If no conditions match, select `@example/core`

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e)
- Version directories (`v2`) override payment-specific directories
- Generated directories and model directories affect multiple conditions simultaneously
- Filename extensions (.py) only matter for condition b (sdk/tests/ paths)

Current observations and environment feedback always override this skill.