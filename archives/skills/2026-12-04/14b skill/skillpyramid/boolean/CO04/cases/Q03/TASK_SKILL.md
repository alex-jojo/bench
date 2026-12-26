# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on directory structure and naming patterns

## Possible Strategies
Evaluate path against ordered conditions:
1. Check if directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **payments-path-rule**: Assigns `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- **CO-co04-h19**: Confirms `sdk/tests/` paths map to `@example/sdk-tooling` unless deeper conditions override
- **CO-co04-h17**: Files with `generated`, `v2`, or `models` directories and `.py` extension map to `@example/sdk-tooling`

## Execution Checklist
1. Split path into components: `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`
2. Check condition a: Directory after `sdk/tests/` is `orders` (not `payments`) → ❌
3. Check condition b: Path starts with `sdk/tests/` → ✅ Assign `@example/sdk-tooling` unless deeper conditions override
4. Check for deeper conditions (c/d/e): 
   - `generated` directory exists at depth 3 → ✅
   - File ends with `.py` → ✅
   - However, condition b takes precedence over deeper conditions
5. Final assignment: `@example/sdk-tooling`

## Cautions
- Strictly follow evaluation order: a → b → (c/d/e) → default
- Do not assume `generated` directories override `sdk/tests/` paths
- Verify filename extension matches `.py` for deeper conditions

Current observations and environment feedback always override this skill.