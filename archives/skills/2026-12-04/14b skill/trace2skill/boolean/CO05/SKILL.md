# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/`, identify the filename.
2. Evaluate conditions in this strict order: a → b → c/d/e → default.
3. For condition a: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments` and stop further checks.
4. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
5. If neither a nor b apply, check for any directory component (at any depth) matching `generated`, `v2`, or `models` (conditions c/d/e). If any match, assign `@example/sdk-tooling`.
6. If none apply, default to `@example/core`.

**Critical**: Always evaluate conditions in strict order (a → b → c/d/e). Deeper components never override earlier matches. Filename extensions (e.g., `.py`) are irrelevant for c/d/e.

## Repository Evidence
Use observations from this repository to guide the choice.

### Key Path Patterns and Evaluation Rules
- `sdk/src/payments/...` → `@example/payments` (condition a)
- `sdk/tests/payments/...` → `@example/payments` (condition a)
- `sdk/tests/v2/models/...` → `@example/quality` (condition b)
- `generated/models/...` → `@example/sdk-tooling` (conditions c and e)
- `utils/file.py` → `@example/core` (default)

### Evaluation Order and Overrides
- Condition a (payments directory) takes precedence over all other conditions.
- Condition b (sdk/tests/) applies only if a is false.
- Conditions c/d/e (generated/v2/models) apply only if a and b are false.
- Deeper components (e.g., `v1/generated/models/`) do not override earlier matches.

### Failure Examples
- `sdk/tests/payments/v1/generated/models/test_refund.py` → `@example/payments` (not `@example/sdk-tooling`) due to condition a.
- `sdk/src/generated/models/file.py` → `@example/sdk-tooling` (condition c/e) only if condition a is false.
- `tests/auth/test_utils.py` → `@example/core` (not condition b) due to missing `sdk/` prefix.

### Feedback Semantics
- Incorrect submissions only rule out the submitted label, not the correct one.
- Use observations to confirm correct labels, not to infer them from incorrect feedback.

## References
Consult a linked note when applicable to the current path.

[Classification Evidence](references/classification-evidence.md): Detailed examples of condition evaluation and edge cases.
[Condition Evaluation Order](references/condition-evaluation.md): Priority rules and examples.
[Directory Component Checklist](references/condition-checklist.md): Steps to validate path conditions.


## File references/classification-evidence.md

---
name: classification-evidence
description: Examples of condition evaluation for routing decisions
---

## Condition Evaluation Examples

### Condition a: `payments` directory
- ✅ `sdk/src/payments/processor.py` → `@example/payments`
- ❌ `sdk/src/payments_v2/processor.py` → not condition a (later directory named `payments` is ignored)

### Condition b: `sdk/tests/` prefix
- ✅ `sdk/tests/auth/test_utils.py` → `@example/quality`
- ❌ `tests/auth/test_utils.py` → not condition b (must start with `sdk/tests/`)

### Conditions c/d/e: Generated, v2, models directories
- ✅ `sdk/src/generated/models/file.py` → `@example/sdk-tooling` (matches c and e)
- ✅ `sdk/src/v2/api/file.py` → `@example/sdk-tooling` (matches d)
- ❌ `sdk/src/generated_models/file.py` → no match (directory name is `generated_models`, not `generated`)

### Default Fallback
- ✅ `utils/file.py` → `@example/core`
- ✅ `sdk/src/core/file.py` → `@example/core` (no condition matches)

## File references/condition-checklist.md

---
name: condition-checklist
description: Steps to validate path conditions for routing
---

## Directory Component Verification

For conditions c, d, e:
1. Split the full path into components using '/'
2. Iterate through all components except the filename
3. Check if any component matches 'generated', 'v2', or 'models'
4. If any match, condition 3 is satisfied (regardless of filename)

## Composite Condition Validation

For condition 3: (c OR d OR e)
- Must have at least one directory match (c/d/e)
- No filename dependency
- All three conditions are evaluated in order

## File references/condition-evaluation.md

```markdown
# Condition Evaluation Order Guide

## Priority Rules
1. **Check condition a first**: If the path contains 'sdk/src/payments/' or 'sdk/tests/payments/', immediately assign to @example/payments.
2. **Then check condition b**: If the path starts with 'sdk/tests/', assign to @example/quality.
3. **For other cases**, check if any directory component is 'generated', 'models', or 'v2' (conditions c/e/d). Assign to @example/sdk-tooling if any of these exist.
4. **Default**: Assign to @example/core if none of the above apply.

## Key Examples
- `sdk/tests/payments/api.py` → condition a applies
- `sdk/tests/generated/models/file.py` → condition b applies
- `sdk/src/other/module/v2/file.py` → condition d applies
- `lib/core/utils.py` → default to @example/core
```

