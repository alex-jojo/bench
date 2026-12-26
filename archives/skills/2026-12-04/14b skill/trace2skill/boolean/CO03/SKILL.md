# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename.
2. Check condition a: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`? If true, assign @example/payments and stop further checks.
3. If not, check condition b: Does the path start with `sdk/tests/`? If true, assign @example/quality.
4. If neither, search the entire path for `generated`, `v2`, or `models` directories (conditions c/d/e). If any match, assign @example/sdk-tooling.
5. Default to @example/core if no conditions match.

**Critical Rules**:
- For condition a, only check the immediate subdirectory of `sdk/src/` or `sdk/tests/`. Ignore deeper `payments` directories.
- For conditions c/d/e, scan all path components at any depth, not just the immediate parent.
- Only consider `.py` files for fact f (filename extension). Ignore other extensions and filename content.

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Evaluation Order
Always check conditions in this sequence: a → b → (c/d/e). For example, a `sdk/src/payments/` path satisfies condition a and must be assigned @example/payments even if it also contains `generated/` directories.

### Condition-to-Team Mapping
- **Condition a** (payments directory) → @example/payments
- **Condition b** (sdk/tests/*) → @example/quality
- **Conditions c/d/e** (generated/v2/models directories) → @example/sdk-tooling
- **Default** → @example/core

### Failure Memory H04
- **Condition a must be checked first** regardless of other components.
- **Ignore deeper `payments` directories** when evaluating condition a.
- **Do not override condition a** with `v2`, `custom`, or other directory components.
- **Evaluation order is strict**: a → b → (c/d/e) → default.

### Case H06: Misclassification Errors
- **Failure**: Path started with `sdk/src/` but agent applied `sdk/tests/` rule (condition b)
- **Failure**: Missed `generated/` directory in path (condition c)
- **Fix**: Always verify exact prefix for condition b, and scan all directories for generated/v2/models at any depth.

### Case H13: Misapplied Condition Priority
- **Failure**: Evaluated `models` or `.py` before checking condition a
- **Fix**: Condition a takes precedence over all other conditions.

### Case H11: Correct Success Pattern
- **Success**: `sdk/tests/payments/v1/generated/models/test_refund.py` → @example/quality (condition b takes precedence over c/d/e)
- **Success**: `sdk/src/payments/v1/generated/file.py` → @example/payments (condition a overrides c)

### Filename Handling Rule
Only consider `.py` files for fact f. Ignore all other file extensions and filename content as per task rules.

## References
See [Classification Evidence](references/classification-evidence.md) for examples of correct condition evaluation order


## File references/classification-evidence.md

---
name: classification-evidence
description: Examples of correct condition evaluation order
---

## Correct Evaluation Examples

### Case 1: sdk/src/payments/api.py
- Matches condition a (payments immediately after sdk/src)
- Team: @example/payments

### Case 2: sdk/tests/payments/models/card.py
- Matches condition a (payments immediately after sdk/tests)
- Team: @example/payments

### Case 3: sdk/tests/generated/models/file.py
- Fails condition a but matches condition b (starts with sdk/tests)
- Team: @example/quality

## Common Mistakes
- Evaluating 'models' or '.py' before checking condition a
- Assuming 'generated' directories imply @example/sdk-tooling without verifying condition precedence
- Misapplying condition b mapping to wrong team
- Skipping depth validation for generated/v2/models directories

