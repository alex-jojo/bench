# Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by applying prioritized path conditions to select the correct team from allowed labels.

## Possible Strategies
1. Parse the file path into components and extract the filename
2. Check if the path matches condition a (payments directory)
3. If not, check if the path matches condition b (tests root)
4. If not, check if any directory component matches generated/v2/models
5. If none match, use the default (filename extension check for .py files)

## Retrieved Lessons
- Uses prioritized conditions (a > b > c/d/e) with filename fallback
- Generated directories (`generated`), versioning directories (`v2`), and `models` directories at any depth trigger `@example/sdk-tooling` team
- The filename suffix (e.g., `.py`, `.ts`) is only relevant for condition b (`.py` files under `sdk/tests/`)

## Execution Checklist
- **Check condition a**: Is the path `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → select `@example/payments`
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → select `@example/quality`
- **Check conditions c/d/e**: Is any directory component `generated`, `v2`, or `models`?  
  - If yes → select `@example/sdk-tooling`
- **Default**: If no conditions match and filename ends with `.py` → select `@example/core`

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e
- Filename extension check (f) is only used when all prior conditions fail
- Generated/v2/models directories at any depth trigger sdk-tooling team

Current observations and environment feedback always override this skill.