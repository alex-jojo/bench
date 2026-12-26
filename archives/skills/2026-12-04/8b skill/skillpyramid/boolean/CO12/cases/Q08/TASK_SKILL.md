# File Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into teams (@example/payments, @example/quality, @example/sdk-tooling, or @example/core) based on path structure and filename patterns.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in priority order:
   - **Condition a**: Does the path contain "payments" immediately after "sdk/src/" or "sdk/tests/"?
   - **Condition b**: Does the path start with "sdk/tests/"?
   - **Condition c/d/e**: Does any directory component equal "generated", "v2", or "models"?
3. Use filename suffix (.py) for final verification if needed

## Retrieved Lessons
- Use strict priority order: a > b > c/d/e
- "payments" directory in sdk/src/ or sdk/tests/ always overrides test directory checks
- Generated/v2/models directories are secondary indicators
- .py files under sdk/tests/ require both path prefix and filename pattern

## Execution Checklist
- Check if path contains "payments" immediately after "sdk/src/" or "sdk/tests/":
  - If yes → select @example/payments
- If not, check if path starts with "sdk/tests/":
  - If yes → select @example/quality
- If not, check for "generated", "v2", or "models" in any directory:
  - If found → select @example/sdk-tooling
- If none match, check if filename ends with .py:
  - If yes → select @example/core
  - If no match → select @example/core by default

## Cautions
- Conditions must be evaluated in exact priority order
- Filename patterns (like .py) are distinct from directory-based rules
- Generated directories and versioning directories are treated as separate conditions
- Always verify against the full path structure, not just filename

Current observations and environment feedback always override this skill.