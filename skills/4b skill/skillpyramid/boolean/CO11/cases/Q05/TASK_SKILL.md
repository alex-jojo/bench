# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path by evaluating directory and filename conditions in order. This skill applies the repository's CODEOWNERS policy to identify the owning team based on the file's path structure.

## Possible Strategies
1. Split the file path into components and check each condition in order: a (payments directory), b (tests path), c (generated directory), d (v2 directory), e (models directory), and default.
2. Evaluate conditions sequentially, prioritizing earlier conditions over later ones.
3. Use the first true condition or default if none are met.

## Retrieved Lessons
- **CO-co11-h17**: Delegates team determination to a reusable capability using ordered path evaluation rules. The path `sdk/src/orders/v2/custom/models/dispatch.py` is evaluated against conditions a-e.
- **CO-co11-h20**: Delegates file path team determination to a reusable capability that evaluates path conditions in order. The skill checks conditions a (sdk/src/payments/), b (sdk/tests/), c (generated), d (v2), e (models), and defaults to core.
- **CO-co11-h16**: Identifies the correct team for test files based on path conditions using a reusable evaluation skill. The skill checks conditions in the specified order.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - Path: `sdk/src/orders/v2/custom/models/dispatch.ts` → Directory after `sdk/src/` is `orders` → **False**.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Path starts with `sdk/src/` → **False**.
- **Check condition c**: Does the path contain a directory component exactly `generated`?  
  - Path components: `sdk/src/orders/v2/custom/models` → No `generated` → **False**.
- **Check condition d**: Does the path contain a directory component exactly `v2`?  
  - Path includes `v2` → **True**. Assign team `@example/core`.
- **Check condition e**: Does the path contain a directory component exactly `models`?  
  - Path includes `models` → **Not checked** (condition d is true).

## Cautions
- Conditions must be evaluated in order: a → b → c → d → e. Earlier conditions override later ones.
- The team label must be one of the allowed options: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`.
- If no conditions are met, use the default (`@example/core`).
- The path must be a valid string path with proper directory structure.

Current observations and environment feedback always override this skill.