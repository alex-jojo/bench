# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on CODEOWNERS policy using ordered condition checks.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for any occurrence of `generated`, `v2`, or `models` in the path (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **CO-co04-h10**: Paths starting with `sdk/tests/payments/` map to `@example/payments` due to condition a.
- **CO-co04-h03**: Paths starting with `sdk/tests/` (condition b) map to `@example/quality` regardless of deeper directories.
- **CO-co04-h08**: Confirmed that `sdk/tests/` paths should map to `@example/quality`, overriding other conditions like `generated` or `models`.

## Execution Checklist
1. **Split the path** into components: `sdk/tests/orders/v2/generated/models/test_dispatch.py` → `['sdk', 'tests', 'orders', 'v2', 'generated', 'models', 'test_dispatch.py']`
2. **Check condition a**: 
   - The directory immediately after `sdk/tests/` is `orders` (not `payments`) → ❌
3. **Check condition b**: 
   - The path starts with `sdk/tests/` → ✅ → Assign `@example/quality`
4. **If condition b were false**, check for `generated`, `v2`, or `models` at any depth (conditions c/d/e) → Not needed here
5. **Default**: Only if none of the above conditions are true → Not applicable here

## Cautions
- Must evaluate conditions in strict order: a → b → c/d/e → default
- The presence of `generated`, `v2`, or `models` at any depth does not override condition a or b
- `@example/quality` takes precedence over `@example/sdk-tooling` for paths starting with `sdk/tests/`

Current observations and environment feedback always override this skill.