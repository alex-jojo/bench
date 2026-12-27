# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using directory structure analysis and filename checks.

## Possible Strategies
1. Analyze the file path for directory structure patterns (payments, tests, generated, v2, models) and filename extensions.
2. Check conditions in order: a (payments), b (tests), c (generated), d (v2), e (models), and f (filename ends with .py).
3. Apply the first matching condition or use the default if none are met.

## Retrieved Lessons
- **CO-co08-h01**: If a file path contains a `v2` directory, the team is `@example/core`.
- **CO-co08-h13**: Use directory structure analysis to determine team ownership based on path conditions.
- **CO-co08-h09**: Delegates directory structure analysis to determine team ownership for paths.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` → No (`orders` is the directory).
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Path: `sdk/src/...` → No.
- **Check condition c**: Does the path contain a directory named `generated`?  
  - Path: `sdk/src/...` → No.
- **Check condition d**: Does the path contain a directory named `v2`?  
  - Path: `v1` is present → No.
- **Check condition e**: Does the path contain a directory named `models`?  
  - Path: `sdk/src/...` → No.
- **Check condition f**: Does the filename end with `.py`?  
  - Filename: `dispatch_codec.py` → Yes.

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- Filename checks (f) only apply if no earlier conditions are met.
- The default team is `@example/sdk-tooling` if none of the conditions are met.
- Current observations and environment feedback always override this skill.