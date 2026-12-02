# File Team Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in priority order: 
   - a) Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
   - b) Check if any directory component is `generated`, `v2`, or `models` → @example/core
   - c) Check if path starts with `sdk/tests/` → @example/quality
3. Use default rule if no conditions match → @example/core

## Retrieved Lessons
- Prioritize conditions in strict order: a → (c/d/e) → b → default
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition
- `@example/payments` takes precedence over all other conditions when applicable

## Execution Checklist
- Split path into components: `sdk`, `tests`, `orders`, `v1`, `custom`, `codecs`, `test_dispatch_codec.py`
- Check condition a: Path does not start with `sdk/src/payments/` or `sdk/tests/payments/`
- Check condition c/d/e: No directory components match `generated`, `v2`, or `models`
- Check condition b: Path starts with `sdk/tests/` → Select `@example/quality`

## Cautions
- Conditions must be evaluated in exact priority order
- Default rule applies only when no other conditions match
- Special handling for nested directory components

Current observations and environment feedback always override this skill.