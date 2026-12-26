# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on '/' and identify the filename.
2. Evaluate conditions in this strict order: a → b → (c/d/e AND f) → default.
3. For condition a: Check if the directory immediately after 'sdk/src/' or 'sdk/tests/' is exactly 'payments'. If true, assign @example/payments and stop evaluation.
4. For condition b: If the path starts with 'sdk/tests/', assign @example/quality immediately.
5. For conditions c/d/e: Check if any directory component (at any depth) is 'generated', 'v2', or 'models' AND the filename ends with `.py` (condition f). If true, assign @example/sdk-tooling.
6. If none of the above apply, default to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

- Condition a takes absolute priority: Paths like `sdk/src/payments/v2/generated/models/refund.py` must map to `@example/payments` despite containing `generated`/`models`.
- Condition b overrides c/d/e: A path like `sdk/tests/orders/v1/models/test_dispatch.py` must trigger `@example/quality` (not `@example/sdk-tooling`).
- Conditions c/d/e apply if `generated`, `v2`, or `models` appear anywhere in the path (not just immediate parents), AND the filename ends with `.py`.
- Example: `sdk/src/models/file.py` satisfies c/e and f → `@example/sdk-tooling`.
- Example: `sdk/src/v2/file.js` does not satisfy f → `@example/core`.
- **H15 Fix**: Condition b (path starts with `sdk/tests/`) must be evaluated before c/d/e. Example: `sdk/tests/payments/v2/generated/test_refund_codec.py` → `@example/quality` (not `@example/payments`).
- **Default Rule**: If none of a, b, or (c/d/e AND f) apply, use `@example/core`. Example: `sdk/src/utils/file.js` → `@example/core`.

## References
Consult a linked note when applicable to the current path.

[Classification Rules](references/classification-evidence.md): Detailed condition combinations and examples.


## File references/classification-evidence.md

---
name: classification-evidence
description: Condition combination examples for routing decisions
---

## Condition Priority Order

1. **a** → `@example/payments`
   *Example: `sdk/src/payments/...` or `sdk/tests/payments/...`*

2. **b** → `@example/quality`
   *Example: `sdk/tests/...` with or without c/d/e*

3. **c OR d OR e AND f** → `@example/sdk-tooling`
   *Example: `sdk/src/models/file.py` or `sdk/src/v2/file.py`*

4. **Default** → `@example/core`
   *Example: `sdk/src/utils/file.js`*

## Key Rules
- Condition a only checks the immediate directory after `sdk/src/` or `sdk/tests/`
- Conditions c, d, e can appear at any depth
- Filenames ending in `.py` (condition f) are required for condition 3
- Condition b (sdk/tests/) overrides c/d/e but does not require f

