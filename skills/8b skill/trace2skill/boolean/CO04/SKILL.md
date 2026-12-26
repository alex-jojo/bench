# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components
2. Evaluate conditions in order: a → b → c/d/e → f. Do not infer ownership from directory names not explicitly defined in rules.
3. Use first true condition's mapped team:
   - a → `@example/payments`
   - b → `@example/quality`
   - c/d/e → `@example/sdk-tooling`
   - Default → `@example/core`
4. Verify file extensions match exact patterns (e.g., .py only). If condition a is satisfied, continue checking subsequent conditions (c/d/e/f) to identify overriding rules.

## Repository Evidence
Use observations from this repository to guide the choice.

### Path Interpretation Rules
Split the path on `/`. The last component is the filename.

a = The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
    Both `sdk/src/payments/` and `sdk/tests/payments/` satisfy a.
    Determine the module from this directory alone. Ignore the filename, the file's business purpose, and any later directory named `payments`.

b = The path starts with `sdk/tests/`.
c = A directory component is exactly `generated`.
d = A directory component is exactly `v2`.
e = A directory component is exactly `models`.
f = The filename ends with `.py`.

For c, d, and e, a matching directory may occur at any depth. It does not have to be the file's immediate parent.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default.

### Condition Mapping
- **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
- **Condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
- **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
- **Default**: If none match, assign to `@example/core`.

### Examples
- `sdk/tests/payments/v1/test.py` → `@example/payments` (a overrides b/c/d/e)
- `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` → `@example/sdk-tooling` (c applies)
- `sdk/tests/utils/test_utils.py` → `@example/quality` (b applies)
- `sdk/src/core/file.py` → `@example/core` (default)

### Condition Evaluation Checklist
1. **Condition a**: Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (exact directory match after sdk/)
2. **Condition b**: Verify path starts with `sdk/tests/` (overrides condition a)
3. **Condition c/d/e**: Check for `generated`, `v2`, or `models` directories at any depth
4. Default: Use `@example/core` for unclassified paths

## References
Consult a linked note when applicable to the current path.

[payment-directory-rules](references/payment-directory-rules.md)
**When to use**: Paths involving `sdk/src/payments/` or `sdk/tests/payments/`.


## File references/payment-directory-rules.md

### Payment Directory Rules
- **Condition a**: The path must start with `sdk/src/payments/` or `sdk/tests/payments/` (exactly). Example: `sdk/src/payments/models.py` satisfies a, but `sdk/src/payments/v2/models.py` also satisfies a (the `v2` directory is ignored).
- **Condition b**: Only applies if a is false. Example: `sdk/tests/refund.py` satisfies b, but `sdk/src/payments/refund.py` does not.

