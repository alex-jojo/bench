# Determine Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file path based on directory and filename patterns, following strict condition priority.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) - this takes precedence over other conditions.
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. Check for `generated` directories (condition c).
4. Check for `v2` directories (condition d).
5. Check for `models` directories (condition e).
6. Check if the filename ends with `.py` (condition f).
7. Default to `@example/core` if none apply.

## Retrieved Lessons
- Condition a (`sdk/tests/payments/`) takes precedence over other conditions.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- Conditions must be evaluated in strict order: a → b → c → d → e → f.

## Execution Checklist
- [Check] Does the path start with `sdk/tests/payments/`? (Condition a)
- [Check] If not, does the path start with `sdk/tests/`? (Condition b)
- [Check] If not, does the path contain a `generated` directory? (Condition c)
- [Check] If not, does the path contain a `v2` directory? (Condition d)
- [Check] If not, does the path contain a `models` directory? (Condition e)
- [Check] If not, does the filename end with `.py`? (Condition f)
- [Default] If none apply, select `@example/core`.

## Cautions
- Always evaluate conditions in the exact order specified (a → b → c → d → e → f).
- `generated`, `v2`, and `models` directories at any depth override lower-priority conditions.
- The default (`@example/core`) applies only when no conditions are met.
- Current observations and environment feedback always override this skill.