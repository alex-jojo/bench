# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Maps file paths to team ownership using prioritized conditions: payments module paths > tests paths > generated/v2/models directories > .py files.

## Possible Strategies
1. Check if path matches payments module pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check if path starts with sdk/tests/
3. If not, check for generated/v2/models directories at any depth
4. Default to .py file handling if no other conditions match

## Retrieved Lessons
- **determine-payments-ownership**: Handles paths starting with `sdk/src/payments/` or `sdk/tests/payments/` by checking the second directory component after `sdk/` is exactly `payments`.
- **co-co01-h04**: Prioritizes `generated`, `v2`, or `models` directories over payments-specific rules when payments conditions are not met.
- **co-co01-h15**: Special handling for `models` directories, defaulting to `@example/core` if present but payments conditions are not met.

## Execution Checklist
- **Check payments module pattern**: Is the path starting with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → **@example/payments** (highest priority)
- **Check tests prefix**: Does the path start with `sdk/tests/` but not `sdk/tests/payments/`?  
  - If yes → **@example/quality** (second priority)
- **Check for generated/v2/models**: Does any directory component match `generated`, `v2`, or `models` at any depth?  
  - If yes → **@example/sdk-tooling** (third priority)
- **Default to .py handling**: If no other conditions match and filename ends with `.py`?  
  - If yes → **@example/core** (lowest priority)

## Cautions
- Conditions are evaluated in strict priority order; earlier conditions override later ones
- Payments module paths (condition a) explicitly override generated/v2/models checks
- Ensure no filename extensions (`.py`) or other conditions override payments-specific rules
- The path `sdk/src/payments/v2/generated/models/refund.py` matches condition a, so it should be mapped to `@example/payments`

Current observations and environment feedback always override this skill.