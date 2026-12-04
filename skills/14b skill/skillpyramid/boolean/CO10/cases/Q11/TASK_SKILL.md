# Path-to-Team Assignment Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a file path to the correct team based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions to assign ownership, prioritizing specific patterns over general defaults.

## Retrieved Lessons
- **path-to-team-assignment-rules**: Provides foundation for evaluating path components against ownership conditions, emphasizing strict evaluation order and directory/file checks.

## Execution Checklist
1. **Check for condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - If yes → Assign `@example/payments` (highest priority).
   - If no → Proceed to next condition.

2. **Check for condition b**: Does the path start with `sdk/tests/`?  
   - If yes → Check if the path contains `generated`, `v2`, or `models` **and** ends with `.py`:  
     - If yes → Assign `@example/sdk-tooling`.  
     - If no → Assign `@example/quality`.  
   - If no → Proceed to next condition.

3. **Check for condition c/d/e + f**: Does the path contain any of `generated`, `v2`, or `models` (at any depth) **and** does the filename end with `.py`?  
   - If yes → Assign `@example/sdk-tooling`.  
   - If no → Proceed to default.

4. **Default**: If none of the above conditions apply → Assign `@example/core`.

## Cautions
- `@example/payments` takes precedence over all other conditions.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- `sdk/tests/` paths default to `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.
- File extensions and directory depth matter for condition evaluation.
- Ensure strict evaluation order: a → b → c/d/e+f → default.

Current observations and environment feedback always override this skill.