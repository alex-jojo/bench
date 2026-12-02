# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b)
2. Check if the directory after `sdk/src/` is `payments` (condition a)
3. Check if any directory component is `generated` (condition c), `v2` (condition d), or `models` (condition e)
4. Check if the filename ends with `.py` (condition f)
5. Use the default team (`@example/core`) if none of the conditions are met

## Retrieved Lessons
- `path-based-team-assignment`: Applies prioritized directory and filename rules to determine team ownership
- `CO-co09-h17`: Delegates file path analysis to a shared skill for consistent team assignment
- `CO-co09-h13`: Assigns `@example/payments` to files in the `sdk/src/payments/` directory

## Execution Checklist
- [ ] Check if path starts with `sdk/tests/` → if true, assign `@example/core`
- [ ] Check if directory after `sdk/src/` is `payments` → if true, assign `@example/payments`
- [ ] Check if any directory component is `generated` → if true, assign `@example/quality`
- [ ] Check if any directory component is `v2` → if true, assign `@example/core`
- [ ] Check if any directory component is `models` → if true, assign `@example/sdk-tooling`
- [ ] Check if filename ends with `.py` → if true, assign `@example/core`
- [ ] If none of the above, assign `@example/core`

## Cautions
- Conditions are evaluated in strict priority order: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py`
- `generated` directories override all except `sdk/tests/`
- Default is only used when none of the conditions are met
- Ensure the path is parsed correctly and conditions are checked in order
- Current observations and environment feedback always override this skill