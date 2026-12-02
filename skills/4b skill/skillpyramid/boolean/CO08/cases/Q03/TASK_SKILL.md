# CODEOWNERS PATH ANALYSIS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on directory structure and predefined conditions, prioritizing the first applicable rule.

## Possible Strategies
1. Split the file path into components starting from the root.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
3. If condition a is not met, check if the path starts with `sdk/tests/` (condition b).
4. If conditions a and b are false, evaluate deeper directories for `generated` (c), `v2` (d), or `models` (e).
5. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **Condition a** (payments directory) takes precedence over other conditions (e.g., `generated`, `v2`, or `.py` filename).
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/payments` when applicable.
- **Condition c** (generated directory) is only checked if a and b are false.
- **Condition e** (models directory) overrides a in specific cases, but not here.

## Execution Checklist
- Split the path into components: `sdk/src/payments/v1/generated/codecs/refund_codec.py`
- Check condition a: Directory after `sdk/src/` is `payments` → **True**
- Assign team: `@example/payments` (condition a is first true)
- No further checks needed as condition a is satisfied

## Cautions
- Conditions are evaluated in strict order: a → b → c → d → e → f.
- Generated directories at any depth (e.g., `generated/`) only affect condition c if a and b are false.
- Filename ending in `.py` (condition f) is irrelevant here since condition a is already satisfied.
- Always prioritize the first true condition; later conditions only apply if earlier ones are false.