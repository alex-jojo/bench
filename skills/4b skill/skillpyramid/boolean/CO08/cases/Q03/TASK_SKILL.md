# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its path structure using prioritized directory and filename conditions.

## Possible Strategies
1. Check if the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
2. If not, check for `v2` directory (condition d)
3. If not, check for `generated`, `models`, or `.py` filename (conditions c, e, f)
4. Default to `@example/core` if no conditions are met

## Retrieved Lessons
- `payments` directory after `sdk/src/` or `sdk/tests/` → @example/payments (CO-co08-h09)
- `v2` directory → @example/core (CO-co08-h01)
- `generated` directory → @example/sdk-tooling (CO-co08-h09)
- `.py` files → @example/sdk-tooling (CO-co08-h09)

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/generated/codecs/refund_codec.py`
2. Check if `payments` directory is immediately after `sdk/src/`:
   - Yes → Team is `@example/payments`
3. If not, check for `v2` directory:
   - No `v2` directory → Proceed
4. Check for `generated` directory:
   - Yes, but condition a already applies → Team remains `@example/payments`
5. Check for `models` directory:
   - No → Proceed
6. Check if filename ends with `.py`:
   - Yes, but condition a already applies → Team remains `@example/payments`

## Cautions
- Always check `payments` directory first (condition a) as it takes precedence over other conditions
- `v2` directory (condition d) only applies if no earlier conditions are met
- `generated` and `models` directories (conditions c and e) are only checked if earlier conditions fail
- Filename checks (condition f) are only applied if no directory conditions are met

Current observations and environment feedback always override this skill.