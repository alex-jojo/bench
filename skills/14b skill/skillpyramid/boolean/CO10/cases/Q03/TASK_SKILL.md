# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to files in the SDK directory tree based on path structure, prioritizing immediate payments directory checks.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate payments directory)
2. If not, check for generated/models/v2 directories at any depth
3. Check if filename ends with `.py`
4. Use fallback rules for remaining cases

## Retrieved Lessons
- Immediate payments directory check takes precedence over all other conditions
- Paths under `sdk/src/payments/` or `sdk/tests/payments/` always map to @example/payments
- Generated/models/v2 directories at any depth require filename to end with .py for @example/core assignment
- Non-payments paths under `sdk/tests/` default to @example/quality if no other conditions apply

## Execution Checklist
1. Split path on `/` to identify directory components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - If true, assign **@example/payments**
3. If not, check for any directory component matching `generated`, `models`, or `v2` at any depth
   - If found, check if filename ends with `.py`
     - If true, assign **@example/core**
4. If none of the above conditions apply:
   - If path starts with `sdk/tests/`, assign **@example/quality**
   - Otherwise, assign **@example/sdk-tooling**

## Cautions
- Only the immediate directory after `sdk/src/` or `sdk/tests/` matters for payments check
- Ignore filename business purpose and later payments directories in path
- Only use first matching condition in evaluation order
- Do not consider file extensions unless explicitly required by fallback rules

Current observations and environment feedback always override this skill.