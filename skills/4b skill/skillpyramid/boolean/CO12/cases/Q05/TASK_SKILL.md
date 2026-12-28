# Determine Codeowner by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against conditions a (payments directory), b (sdk/tests prefix), c/d/e (directory components), and default. Conditions are checked in order: a, then b, then c/d/e, and finally use the default.

## Retrieved Lessons
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/quality` (CO-co12-h12).
- **Condition f** (filename ends with `.py`) may influence team selection in some cases, but it is not part of the three conditions (CO-co12-h10).
- **Condition d** (directory component `v2`) can override defaults when conditions a, b, c are not met (CO-co12-h04).

## Execution Checklist
1. **Check condition a**: Does the path have `payments` immediately after `sdk/src/` or `sdk/tests/`?  
   - Path: `sdk/tests/orders/v2/custom/models/test_dispatch.py` → **No** (directory is `orders`).

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path: `sdk/tests/orders/v2/custom/models/test_dispatch.py` → **Yes**.

3. **Check condition c/d/e**: Are there directory components `generated`, `v2`, or `models`?  
   - `v2` and `models` are present, but **condition b takes precedence**.

4. **Default**: If none of the conditions are met, assign `@example/core`.

## Cautions
- **Condition b** (path starts with `sdk/tests/`) takes precedence over other conditions.
- **Filename `.py`** may influence team selection in some cases, but it is not part of the three conditions.
- Ensure conditions are evaluated in strict order as described.