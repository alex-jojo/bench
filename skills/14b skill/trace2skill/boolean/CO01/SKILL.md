# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename.
2. Check condition a: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to @example/payments and stop further checks.
3. If condition a is false, check condition b: If the path starts with `sdk/tests/`, assign to @example/quality.
4. If both a and b are false, scan all directory components for `generated`, `v2`, or `models` (at any depth). If found, assign to @example/sdk-tooling.
5. If none apply, use the default @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

- Condition a takes precedence: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` must be assigned to @example/payments regardless of other directory components
- Ordered evaluation is mandatory: Once a condition is satisfied, no further checks are performed
- Nested directories (`generated`, `v2`, `models`) only apply if condition a and b are false
- Example: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` → @example/payments (condition a applies)
- Example: `sdk/src/generated/models/v2/file.py` → @example/sdk-tooling (condition c/d/e applies)
- Critical failure pattern: `sdk/tests/orders/v2/generated/models/test_dispatch.py` → @example/quality (condition b applies, not c/d/e)
- Example H18: `sdk/src/payments/v2/custom/codecs/refund_codec.py` → @example/payments (nested directories do not override condition a)
- Default case: `utils/config.py` → @example/core

## References
Consult a linked note when applicable to the current path.

[Condition Evaluation Examples](references/condition-evaluation.md) - Detailed examples of path analysis for each condition


## File references/condition-evaluation.md

---
name: condition-evaluation-examples
description: Examples of how to evaluate path conditions for team assignment
---

## Condition Evaluation Examples

### Example 1: Condition a Match
Path: `sdk/src/payments/api.py`  
- `sdk/src/` → next directory is `payments` (exact match) → @example/payments

### Example 2: Condition a Fail → Condition b Match
Path: `sdk/tests/orders/v2/model.py`  
- `sdk/tests/` → next directory is `orders` (not payments) → check condition b (starts with `sdk/tests/`) → @example/quality

### Example 3: Condition a/b Fail → Condition c/d/e Match
Path: `sdk/src/generated/models/file.py`  
- No condition a/b match → check for `generated` (fact c) anywhere in path → @example/sdk-tooling

### Example 4: Default Case
Path: `utils/config.py`  
- No conditions a-b-c/d/e match → default to @example/core

### Example 5: Nested Directories Do Not Override Condition a
Path: `sdk/src/payments/v2/custom/codecs/refund_codec.py`
- `sdk/src/` → next directory is `payments` (exact match) → @example/payments (not @example/sdk-tooling)

