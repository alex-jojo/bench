---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. If the path starts with `sdk/tests/`, apply condition b (team: @example/quality)
2. Else, check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (team: @example/payments)
3. Else, check for any directory component exactly `generated` (c), `v2` (d), or `models` (e) at any depth (team: @example/core)
4. If none apply, default to @example/core if the filename ends with `.py`

## Repository Evidence
Use observations from this repository to guide the choice.

Path: sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts
- Starts with `sdk/tests/` → condition b applies → team: @example/quality
- `payments` not in immediate directory → condition a invalid
- `v2` directory component → condition d applies but overridden by b
Path: sdk/tests/payments/v2/generated/models/file.py
- `payments` directory after `sdk/tests/` → condition a applies → team: @example/payments
- `v2`/`models` components → condition e also applies but overridden by a
Always check all directory components at any depth for `generated`, `v2`, or `models` even if not immediate parents. Conditions must be evaluated in order: b → a → c/d/e → default.

## References
Consult a linked note when applicable to the current path.
