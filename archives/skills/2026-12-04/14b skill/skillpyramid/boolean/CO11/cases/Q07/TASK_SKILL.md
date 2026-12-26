# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on a strict priority hierarchy of directory components and filename patterns.

## Possible Strategies
Evaluate the file path against priority-based conditions in the following order:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Use default if none apply

## Retrieved Lessons
- **CO-co11-h04**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are directly assigned to `@example/payments` regardless of deeper subdirectories.
- **priority-based-path-to-team-mapping**: Condition a takes precedence over all other conditions. If satisfied, no further checks are needed.
- **CO-co11-h08**: Paths matching condition a are explicitly mapped to `@example/payments` using shared priority logic.

## Execution Checklist
1. **Check condition a**: Confirm the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`:
   - File path: `sdk/src/payments/v2/custom/models/refund.py`
   - This satisfies condition a (`sdk/src/payments/` is the immediate subdirectory)
   - Assign to `@example/payments` and stop evaluation

2. **If condition a is not met**, check condition b (path starts with `sdk/tests/`), then check for `generated`, `v2`, or `models` directories (conditions c/d/e).

3. **If none apply**, default to `@example/quality` (though this case should not occur for the given path).

## Cautions
- Strictly follow evaluation order: condition a > condition b > conditions c/d/e
- Ignore later directory names after an initial `payments` match
- Python file extension (`.py`) is only relevant for conditions involving `generated`, `v2`, or `models` directories
- Do not assume `@example/sdk-tooling` or `@example/core` unless conditions b or c/d/e are explicitly met

Current observations and environment feedback always override this skill.