# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Split the file path into components using `/` as delimiter
2. Check conditions in strict order:
   - **Condition a**: Verify if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - **Condition b**: Check if path starts with `sdk/tests/` (only if condition a fails)
   - **Condition c/d/e**: Search for `generated`, `v2`, or `models` directories at any depth (only if previous conditions fail)
   - **Default (condition f)**: Use `.py` file extension as fallback
3. Return the first matching team label from allowed options

## Retrieved Lessons
- sdk-team-ownership-rules: Conditions are evaluated in strict order (a → b → c/d/e → f). Payments directory immediately after `sdk/src/` or `sdk/tests/` always takes precedence. File extensions only serve as fallback when no directory patterns match.

## Execution Checklist
- Split path into components: `sdk`, `src`, `payments`, `v2`, `custom`, `models`, `refund.py`
- Check condition a: Path starts with `sdk/src/payments/` → **True**
- Assign team: @example/payments (condition a takes precedence over other patterns)
- Confirm no higher-priority conditions apply
- Return final label: @example/payments

Current observations and environment feedback always override this skill.