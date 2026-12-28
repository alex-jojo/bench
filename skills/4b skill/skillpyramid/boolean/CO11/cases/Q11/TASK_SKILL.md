# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path by evaluating it against predefined conditions in order.

## Possible Strategies
Evaluate the file path against conditions a-e in sequence. Condition b (path starts with `sdk/tests/`) is met for the given path, triggering the team assignment.

## Retrieved Lessons
- Condition b takes precedence over other conditions when the path starts with `sdk/tests/`.
- The team label is determined by the first true condition in the ordered evaluation.

## Execution Checklist
- Check if the path starts with `sdk/tests/` (condition b). If true, assign team `@example/payments`.
- If condition b is not met, check for other conditions (c, d, e) in order.
- If no conditions are met, use the default team label.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e).
- The team label must be one of the allowed options.
- The path must be a valid string path.
- Current observations and environment feedback always override this skill.