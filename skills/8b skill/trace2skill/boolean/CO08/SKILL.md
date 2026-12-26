---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition 'a' first**: Split the path into components. If the path starts with `sdk/src/` or `sdk/tests/` and the immediate next directory is exactly `payments`, map to @example/payments. Example: `sdk/tests/payments/v1/custom/models/test_refund.py` satisfies condition a (immediate subdir after sdk/tests is `payments`) → @example/payments.
2. **Check condition 'b' next**: If the path starts with `sdk/tests/` but condition 'a' is false, map to @example/quality.
3. **Check conditions 'c'/'d'/'e'**: If any directory component is `generated`, `v2`, or `models` (at any depth), map to @example/sdk-tooling (for generated/models) or @example/core (for v2).
4. **Check condition 'f'**: If the filename ends with `.py` and no prior conditions apply, map to @example/core.
5. **Default**: If none apply, map to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition-to-Team Mapping
- **Condition a (payments directory)** → @example/payments
- **Condition b (sdk/tests/)** → @example/quality
- **Condition d (v2)** → @example/core
- **Condition e (models)** → @example/sdk-tooling
- **Condition c (generated)** → @example/sdk-tooling
- **Condition f (.py files)** → @example/core (final fallback)

### Evaluation Order
Always check **a → b → c/d/e → f** sequentially. Higher-priority conditions override lower ones. For example, a payments directory (a) always takes precedence over v2 (d) or models (e). Subdirectories like `generated` or `v2` only influence ownership if higher-priority rules (like 'a' or 'b') are not satisfied.

### Directory Parsing
- Split paths into components using `/`.
- For condition a: Verify the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/tests/payments/...` satisfies a, but `sdk/tests/payments/v1/...` still satisfies a).
- For conditions c/d/e: Search all components (e.g., `generated/models/...` satisfies both c and e).

### Learned Findings
- **Priority order is critical**: Condition 'a' must override subdirectory checks like 'generated' or 'v2'.
- **Filename extensions are final**: '.py' files satisfy condition 'f' but do not override directory-based ownership.

### Critical Path Examples
- `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` satisfies condition a (payments directory) and c (generated) → @example/payments.
- `sdk/src/payments/models/file.py` satisfies condition a (payments directory) and e (models) → @example/payments.
- `sdk/tests/unit_tests/test_utils.py` satisfies condition b (sdk/tests/) → @example/quality.
- `sdk/src/orders/v1/custom/models/dispatch.ts` satisfies condition e (models) → @example/sdk-tooling.
- `sdk/tests/other_dir/file.py` satisfies condition f (.py) and no higher conditions → @example/core.

## References
Consult a linked note when applicable to the current path.
