---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename
2. Evaluate conditions in this strict order: a → b → (c/d/e) → default
3. For condition a: Verify the directory **immediately after** `sdk/src/` or `sdk/tests/` is **exactly** `payments` (case-sensitive). If true, assign @example/payments and stop further checks.
4. For condition b: If the path starts with `sdk/tests/` and no higher-priority condition applies, assign @example/quality.
5. For conditions c/d/e: Scan **all directory components at any depth** for exact matches (`generated`, `v2`, `models`). If found, assign @example/sdk-tooling.
6. If no conditions match, default to @example/core only after explicit verification.

## Repository Evidence
Use observations from this repository to guide the choice.

- Example: `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` contains `generated` at depth 3, satisfying condition c → @example/sdk-tooling.
- Critical rule: Condition a (payments directory immediately after sdk/src/ or sdk/tests/) takes absolute precedence. Example: `sdk/tests/payments/v2/generated/models/refund.test.ts` → @example/payments.
- Error case H12: `sdk/tests/orders/v1/custom/models/test_dispatch.py` failed because condition a was incorrectly checked before b. Correct workflow: Check a → if false, check b → if false, check c/d/e.
- Error case H13: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` was misclassified as payments but contains `v2` → must trigger condition c/d/e → @example/sdk-tooling.
- Always scan all directory components for `generated`, `v2`, or `models` at any depth, not just immediate parents.
- **H19 - Critical Failure**: Misapplied Condition 3 by ignoring filename extension check (.ts instead of .py). Condition 3 requires both directory components (generated/v2/models) AND .py extension. Evaluation order is critical - earlier conditions (a/b) must be definitively ruled out before checking later conditions.
- **CODEOWNERS Alignment**: Files in `sdk/src/payments/` with `.py` extensions are owned by @example/quality per CODEOWNERS policy.
- **Success Case H18**: `sdk/tests/payments/...` unambiguously maps to @example/payments.
- **Success Case H10**: Paths starting with `sdk/tests/` consistently map to @example/sdk-tooling.
- **Ambiguous Paths**: Multiple facts coexisting default to @example/core (H08).

## References
Consult a linked note when applicable to the current path.
