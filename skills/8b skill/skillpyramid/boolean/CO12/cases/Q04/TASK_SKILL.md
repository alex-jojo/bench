# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership label based on file path patterns, prioritizing payments directories, tests paths, and generated/v2/models + .py files.

## Possible Strategies
1. Check if the path matches `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check if the path contains `generated`, `v2`, or `models` directories **and** the filename ends with `.py` (conditions c/d/e + f) → @example/core
4. Default to @example/sdk-tooling if none of the above apply

## Retrieved Lessons
- Prioritize payments directories (a) > tests paths (b) > generated/v2/models + .py (c/d/e + f) > default
- Maintain original order for non-conflicting cases
- Do not assume file content or business logic

## Execution Checklist
- **Check condition a**: Is the path `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → select @example/payments
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → select @example/quality
- **Check condition c/d/e + f**: Does the path contain `generated`, `v2`, or `models` directories **and** filename ends with `.py`?  
  - If yes → select @example/core
- **Default**: If all previous conditions fail → select @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict priority order
- .py files default to core team unless overridden by higher priority conditions
- Ensure the filename extension matches exactly (e.g., `.py` not `.PY` or `.pyc`)
- Avoid assuming file content or business logic

Current observations and environment feedback always override this skill.