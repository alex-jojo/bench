---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: Verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`) → submit `@example/payments`. This overrides all other conditions.
2. **Check condition b next**: If the path starts with `sdk/tests/` but does not satisfy condition a (e.g., `sdk/tests/file.py`) → submit `@example/quality`.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth (e.g., `generated/models/file.py`) → submit `@example/sdk-tooling`.
4. **Default**: For `.py` files not matching above rules (e.g., `file.py`) → submit `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
1. **Condition a > b > c/d/e**: Evaluate conditions in this strict order. For example:
   - `sdk/tests/payments/file.py` → satisfies a → `@example/payments`
   - `sdk/tests/file.py` → satisfies b → `@example/quality`
   - `sdk/src/otherdir/generated/file.py` → satisfies c → `@example/sdk-tooling`
2. **Ignore deeper directories**: Directories like `generated`, `v2`, or `models` located further down the path do not override the immediate directory after `sdk/src/` or `sdk/tests/`.
3. **Filename relevance**: Only files ending with `.py` (condition f) influence the default team (`@example/core`).

### Key Pattern
Paths like `sdk/tests/payments/generated/models/file.py` satisfy condition a (payments directory) and are routed to `@example/payments`. When a path starts with `sdk/tests/` and contains both `generated` and `models` directories, prioritize condition a over b.

## References
Consult a linked note when applicable to the current path.

references/classification-evidence.md - Detailed examples of condition evaluation order and directory verification
