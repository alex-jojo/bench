# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path structure using prioritized directory checks.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
3. Check if the path contains a `v2` directory (condition d).
4. Check if the path contains a `generated` directory (condition c).
5. Check if the path contains a `models` directory (condition e).
6. Check if the filename ends with `.py` (condition f).

## Retrieved Lessons
- **CO-co08-h01**: If the path contains a `v2` directory, the team is `@example/core`.
- **CO-co08-h15**: If the path starts with `sdk/tests/`, the team is `@example/quality`.
- **CO-co08-h13**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`.

## Execution Checklist
1. **Check condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.  
   - For the path `sdk/tests/payments/v1/generated/models/test_refund.py`, this is true.  
   - **Team**: `@example/payments`.

2. **If condition a is false**, check condition b: The path starts with `sdk/tests/`.  
   - For this path, condition a is true, so this step is skipped.

3. **If conditions a and b are false**, check condition d: The path contains a `v2` directory.  
   - This path does not contain `v2`, so this step is skipped.

4. **If conditions a, b, and d are false**, check condition c: The path contains a `generated` directory.  
   - This path contains `generated`, but condition a is already true, so this step is skipped.

5. **If conditions a, b, d, and c are false**, check condition e: The path contains a `models` directory.  
   - This path contains `models`, but condition a is already true, so this step is skipped.

6. **If all previous conditions are false**, check condition f: The filename ends with `.py`.  
   - This path ends with `.py`, but condition a is already true, so this step is skipped.

## Cautions
- Ensure the `payments` directory is immediately after `sdk/src/` or `sdk/tests/`.
- Prioritize condition a over condition b.
- If `v2` is present, it takes precedence over other conditions.
- The filename check (f) only applies if no earlier conditions are met.
- Current observations and environment feedback always override this skill.