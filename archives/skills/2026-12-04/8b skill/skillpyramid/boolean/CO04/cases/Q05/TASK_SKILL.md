# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path conditions against repository CODEOWNERS policy.

## Possible Strategies
1. Check if path matches payments module condition (a)
2. Check if path starts with tests directory (b)
3. Check for presence of generated/v2/models directories (c/d/e)
4. Default to filename extension check (f)

## Retrieved Lessons
- Use hierarchical priority of path conditions to determine team ownership
- Conditions must be evaluated in strict priority order
- Overlapping conditions (e.g., sdk/tests/payments/) are resolved by the priority order

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` or `sdk/src/payments/` → Team: @example/payments
- If not, check if path starts with `sdk/tests/` → Team: @example/quality
- If not, check for any directory component being `generated`, `v2`, or `models` → Team: @example/sdk-tooling
- If none of the above, check if filename ends with `.py` → Team: @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- Filename extensions only apply as default
- Overlapping conditions are resolved by priority order

Current observations and environment feedback always override this skill.