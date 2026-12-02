# File Team Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path conditions against team ownership rules.

## Possible Strategies
1. Split the file path into components and identify the filename
2. Check conditions in priority order:
   - Condition a: Check if path starts with `sdk/tests/payments/` or `sdk/src/payments/`
   - Condition b: Check if path starts with `sdk/tests/` (but not payments)
   - Condition c/d/e: Check if any directory component is `generated`, `v2`, or `models`
3. Apply default rule if no conditions match

## Retrieved Lessons
- Use strict priority order for conditions: payments directory > test paths > generated/v2/models directories
- Filename extensions are irrelevant unless explicitly tied to a condition
- Overlapping conditions (e.g., `sdk/tests/payments/`) are resolved by priority order

## Execution Checklist
- Split path into components: `sdk`, `tests`, `orders`, `v1`, `generated`, `codecs`, `test_dispatch_codec.py`
- Check condition a: Path does not start with `sdk/tests/payments/` → false
- Check condition b: Path starts with `sdk/tests/` → true
- Do not check c/d/e as condition b is already true
- Output label: @example/quality

## Cautions
- Conditions must be evaluated in strict priority order
- Ensure path splitting correctly identifies directory components
- Avoid assuming filename extensions have special meaning unless explicitly stated

Current observations and environment feedback always override this skill.