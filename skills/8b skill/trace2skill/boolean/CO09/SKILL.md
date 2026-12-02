# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if path starts with `sdk/tests/` (condition b) → team @example/quality
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a) → team @example/payments
3. Systematically evaluate all components for `generated` (c), `v2` (d), or `models` (e) at any depth → team @example/sdk-tooling
4. Default → team @example/core

⚠️ Critical: Only exact matches count. 'v1' ≠ 'v2', 'generated_models' ≠ 'generated'.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
1. Check condition b (sdk/tests/) before condition a (payments directory)
2. Evaluate conditions in this order: b → a → c/d/e → default

### Condition-Team Mapping
- condition b → @example/quality
- condition a → @example/payments
- condition c/d/e → @example/sdk-tooling
- default → @example/core

⚠ **Depth Awareness**: Directories like `generated`/`v2`/`models` can appear at any depth but do not override condition b if present.

### Condition Examples
- `sdk/tests/payments/test.py` → condition b → @example/quality
- `sdk/src/payments/codec.py` → condition a → @example/payments
- `sdk/src/orders/v1/generated/models/dispatch.py` → condition c/e → @example/sdk-tooling
- `sdk/src/orders/file.py` → default → @example/core

## References
Consult a linked note when applicable to the current path.


## References

## References
- [Test Path Handling](references/test-path-handling.md): Special considerations for sdk/tests/ paths
- [Condition Order](references/condition-order.md): Detailed explanation of condition evaluation sequence and examples

## File references/condition-order.md

## Condition Evaluation Priority
1. **Tests First**: Any path starting with `sdk/tests/` immediately maps to @example/quality
2. **Models Override**: Presence of 'models' in any directory component (e.g., `sdk/src/models/`, `generated/models.py`) selects @example/core
3. **Payments Logic**: Only apply if path starts with `sdk/src/payments/` or `sdk/tests/payments/`

Always check conditions in this exact order. Never use directory names alone to infer ownership.

## File references/test-path-handling.md

## Test Path Handling
Paths starting with `sdk/tests/`:
- Always map to @example/quality
- Ignore deeper directory structures
- Do not apply conditions a/c/d/e unless explicitly required by repository structure

