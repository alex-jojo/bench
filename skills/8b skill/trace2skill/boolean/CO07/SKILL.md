---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if path starts with `sdk/tests/` (condition b). If true, route to @example/quality.
2. If not, check if directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, route to @example/payments.
3. If neither, check for `generated`, `v2`, or `models` directories (conditions c/d/e) at any depth. If true, route to @example/sdk-tooling.
4. **Default to @example/quality** if none of the above apply.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition-to-Team Mappings
- **Condition b**: `sdk/tests/` → @example/quality
- **Condition a**: `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
- **Conditions c/d/e**: Any directory named `generated`, `v2`, or `models` at any depth → @example/sdk-tooling
- **Default**: If none match, route to @example/quality

### Success Cases
- `sdk/tests/payments/v1/file.py` → condition b triggered, team @example/quality (confirmed correct)
- `sdk/src/payments/generated/file.py` → condition a triggered, team @example/payments
- `sdk/src/models/file.py` → conditions c/d/e triggered, team @example/sdk-tooling
- `sdk/tests/payments/v2/models/file.py` → condition b overrides a, team @example/quality

### Path Interpretation Rules
Split the path on `/`. The last component is the filename.

a = The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
    Both `sdk/src/payments/` and `sdk/tests/payments/` satisfy a.
    Determine the module from this directory alone. Ignore the filename, the file's business purpose, and any later directory named `payments`.

b = The path starts with `sdk/tests/`.
c = A directory component is exactly `generated`.
d = A directory component is exactly `v2`.
e = A directory component is exactly `models`.

For c, d, and e, a matching directory may occur at any depth. It does not have to be the file's immediate parent.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default.

## References
Consult a linked note when applicable to the current path.
