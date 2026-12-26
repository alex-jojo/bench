# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on the CODEOWNERS policy using structured condition checks.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) and map to team labels using fallback defaults when no conditions are met.

## Retrieved Lessons
- "sdk-path-to-payments-team" (maps payments module paths to @example/payments)
- "CO-co07-h02" (handles test paths with @example/quality and fallbacks)
- "CO-co07-h19" (delegates payments module ownership to atomic rules)

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`
2. Check condition a: Is the immediate directory after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - `sdk/src/orders/` → No
3. Check condition b: Does the path start with `sdk/tests/`?  
   - `sdk/src/` → No
4. Check conditions c/d/e: Does any directory component equal `generated`, `v2`, or `models`?  
   - `orders`, `v1`, `custom`, `codecs` → No
5. Apply default team assignment:  
   - Based on CO-co07-h02, default to `@example/core` when no conditions match

## Cautions
- Default team assignment requires repository-specific policy knowledge
- Condition evaluation order is critical for correct mapping
- `v1` directory does not trigger `v2` condition
- No explicit rule for `orders`/`custom` directories - relies on default fallback

Current observations and environment feedback always override this skill.