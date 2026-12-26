---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: Verify if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate directory after `sdk/src/`/`sdk/tests/` is exactly `payments`). Select @example/payments if true.
2. **Check condition b**: If a fails, check if path starts with `sdk/tests/`. Select @example/quality if true.
3. **Check conditions c/d/e**: If a/b fail, look for `generated`, `v2`, or `models` directories at any depth. Select @example/sdk-tooling if found.
4. **Check condition f**: If all above fail, verify filename ends with `.py`. Select @example/core if true.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority and Team Mapping
- **Condition a (payments directory)**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments` (overrides all other conditions).
- **Condition b (sdk/tests/ path)**: Paths starting with `sdk/tests/` → `@example/quality` (evaluated after a).
- **Condition c/d/e (generated/v2/models)**: Any directory named `generated`, `v2`, or `models` at any depth → `@example/sdk-tooling` (evaluated after a and b).
- **Default (f)**: Filename ends with `.py` → `@example/core` (last resort).

### Evaluation Order
Conditions are checked in sequence: a → b → c/d/e → f. Deeper directories (e.g., `v2/custom`) are ignored for condition a. Filename extensions are irrelevant for team selection.

### Examples
- `sdk/src/payments/v1/generated/models/refund.ts` → matches `sdk/src/payments/` (condition a) and overrides `generated`/`models` (c/e)
- `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → matches condition b (prefix) → @example/quality
- `sdk/src/payments/v1/generated/codecs/refund_codec.ts` → matches condition c (generated directory) → @example/sdk-tooling
- `sdk/tests/payments/v2/custom/models/refund.test.ts` → matches no condition → @example/core

## References
Consult a linked note when applicable to the current path.
