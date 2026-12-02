# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components.
2. Evaluate conditions in this order:
   - **a**: Directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → @example/payments
   - **b**: Path starts with `sdk/tests/` → @example/quality
   - **c/d/e**: Any directory component is `generated`, `v2`, or `models` → @example/sdk-tooling
   - **f**: Filename ends with `.py` → @example/core
3. Use the first true condition to select the team. Default to @example/core if none apply.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Rules
1. **Priority Order**: Evaluate conditions in this sequence: a → b → (c/d/e) → f. Higher-priority conditions override lower ones.
2. **Condition a**: Split the path into components. If the path starts with `sdk/src/` or `sdk/tests/`, check the immediate next directory: if it is exactly `payments`, assign `@example/payments` (ignore deeper directories like `v2` or `models`).
3. **Condition b**: If path starts with `sdk/tests/`, use `@example/quality` regardless of deeper directories.
4. **Conditions c/d/e**: Check for `generated`, `v2`, or `models` directories at any depth only if a/b are false. Verify directory hierarchies exist in the path.
5. **Condition f**: `.py` files follow the above rules for directory parsing and condition evaluation.

## References
Consult a linked note when applicable to the current path.

- [path-interpretation.md](references/path-interpretation.md): Detailed explanation of directory-component-to-team mapping
- [condition-evaluation.md](references/condition-evaluation.md): Strict order for applying path classification rules


## File references/condition-evaluation.md

## Condition Evaluation Priority
1. **Condition a** (`sdk/src/payments/` or `sdk/tests/payments/`) is checked first
2. **Condition b** (`sdk/tests/` prefix) is checked next
3. **Conditions c/d/e** (`generated`, `v2`, `models` at any depth)
4. Default to @example/core

Always apply conditions in this strict order. Never skip or reorder.

## File references/path-interpretation.md

### Path Interpretation Details
- **a** (`payments` directory): `@example/payments`
- **b** (`sdk/tests/`): `@example/quality`
- **c/d/e** (`generated`, `v2`, or `models`): `@example/sdk-tooling`
- **f** (`.py` files): `@example/core`

Priority order: Check for explicit markers like `v2` before broader patterns.

