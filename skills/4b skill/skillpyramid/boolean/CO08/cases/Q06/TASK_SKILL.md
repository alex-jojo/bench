# CODEOWNERS_PATH_ANALYSIS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on directory structure and condition priority.

## Possible Strategies
1. Split the path into components.
2. Check conditions in order: a (payments directory), b (sdk/tests prefix), c (generated), d (v2), e (models).
3. Apply the first true condition, or default to `@example/core` if none match.

## Retrieved Lessons
- **CO-co08-h08**: `generated` (c) takes precedence over `v2` (d) when both are present.
- **CO-co08-h14**: `models` (e) overrides `v2` (d) when both are present.
- **CO-co08-h01**: `v2` (d) maps to `@example/core`.
- **CO-co08-h05**: `generated` (c) maps to `@example/sdk-tooling`.
- **CO-co08-h09**: `payments` (a) maps to `@example/payments`.

## Execution Checklist
- **Split the path** into components: `sdk/src/orders/v2/custom/codecs/dispatch_codec.py`.
- **Check condition a**: Directory after `sdk/src/` is `orders` → **false**.
- **Check condition b**: Path starts with `sdk/tests/` → **false**.
- **Check condition c**: Any directory component is `generated` → **false**.
- **Check condition d**: Any directory component is `v2` → **true** (orders/v2/...).
- **Check condition e**: Any directory component is `models` → **false**.
- **Apply condition d**: Team is `@example/core`.

## Cautions
- Ensure directory components are checked at all depths, not just immediate parents.
- Prioritize condition order strictly (a → b → c → d → e).
- If `models` (e) is present and `v2` (d) is also present, `models` takes precedence.
- The filename ending in `.py` (f) is irrelevant unless no other conditions are met.