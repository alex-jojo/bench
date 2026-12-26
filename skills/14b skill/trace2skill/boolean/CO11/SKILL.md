# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the file path by '/' and identify the filename
2. Check conditions in this order: a → b → c/d/e → default
3. For condition a: Verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → assign to @example/payments
4. For condition b: Check if the path starts with `sdk/tests/` → if no deeper c/d/e match, assign to @example/core
5. For c/d/e: Search any depth for directories named `generated`, `v2`, or `models` → if found AND filename ends with `.py`, assign to @example/sdk-tooling
6. If none apply and filename ends with `.py`, assign to @example/quality
7. Default to @example/core if no conditions match

## Repository Evidence
Use observations from this repository to guide the choice.

| Condition | Team Assignment |
|-----------|------------------|
| a (immediate payments after sdk/src/ or sdk/tests/) | @example/payments |
| b (sdk/tests/) | @example/quality |
| c/d/e (generated/v2/models at any depth) + .py | @example/sdk-tooling |
| .py (without c/d/e) | @example/quality |
| Default | @example/core |

### Path Evaluation Priority Rules

1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
2. **Condition b**: If the path starts with `sdk/tests/` but no deeper c/d/e match, assign to `@example/core`.
3. **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models` (in any depth) AND filename ends with `.py`, assign to `@example/sdk-tooling`.
4. **.py fallback**: If filename ends with `.py` but no c/d/e match, assign to `@example/quality`.
5. **Default**: All other paths go to `@example/core`.

Examples:
- `sdk/tests/payments/v1/custom/models/refund.test.ts` → @example/payments (condition a)
- `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` → @example/sdk-tooling (c + f)
- `sdk/src/payments/api.py` → @example/payments (condition a)
- `sdk/tests/orders/v2/generated/models/refund.test.ts` → @example/sdk-tooling (c + f)
- `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` → @example/payments (condition a takes precedence over c/f)
- `sdk/src/core/utils.py` → @example/core (no conditions match)

## References
Consult a linked note when applicable to the current path.

[Condition Mapping Examples](references/classification-evidence.md) | [Path Interpretation Rules](references/conditions.md)


## File references/classification-evidence.md

---
name: classification-evidence
---

## Condition-to-Team Mapping Examples

### Case 1: `sdk/src/payments/` or `sdk/tests/payments/`
- **Condition a**: Directory after `sdk/src/` or `sdk/tests/` is `payments`
- **Team**: `@example/payments`

### Case 2: `sdk/tests/` + `generated`/`v2`/`models` directories
- **Condition b**: Path starts with `sdk/tests/`
- **Condition c/d/e + f**: Contains `generated`, `v2`, or `models` (at any depth) AND filename ends with `.py`
- **Team**: `@example/sdk-tooling` (if a is false)

### Case 3: `.py` files without special directories
- **Condition f**: Filename ends with `.py`
- **Team**: `@example/core` (if no higher conditions apply)

### Case 4: `sdk/tests/` without generated/v2/models
- **Condition b**: Path starts with `sdk/tests/`
- **Team**: `@example/quality` (if a is false and no c/d/e + f)

## File references/conditions.md

```markdown
## Path Interpretation Rules

Evaluate paths using these conditions in order:
1. **a**: Directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
2. **b**: Path starts with `sdk/tests/`.
3. **c/d/e**: Any depth directory component matches `generated`, `v2`, or `models`.

Final decision logic:
- If (c OR d OR e) AND f → @example/sdk-tooling
- Else if b → @example/quality
- Else if a → @example/payments
- Else → @example/core

Key facts:
- f = filename ends with `.py`
- c/d/e match at any depth
- a overrides later 'payments' directories
```

