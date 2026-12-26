# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign @example/payments immediately
3. If condition a is false, check if path starts with `sdk/tests/` (condition b). If true, assign @example/quality
4. If neither a nor b apply, check if any directory component matches `generated`, `v2`, or `models` (conditions c/d/e). If true, assign @example/sdk-tooling
5. Default to @example/core if no conditions match

**Critical rule**: Once condition a is satisfied, ignore all nested directories and file extensions.

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Evaluation Rules
- ✅ Always check condition a first: directory after `sdk/src/` or `sdk/tests/` must be exactly `payments`
- ⚠️ Directory depth doesn't negate condition a: even with `/v2/` or `/models/` subdirectories, condition a still applies
- 📌 Focus only on explicit directory names, not file content or business purpose

### Team Mapping Rules
- **Condition a**: @example/payments
- **Condition b**: @example/quality
- **Conditions c/d/e**: @example/sdk-tooling
- **Default**: @example/core

### Example Paths
- `sdk/src/payments/v2/generated/models/refund.py` → @example/payments (condition a takes precedence)
- `sdk/tests/payments/models/test.py` → @example/payments (condition a applies despite `sdk/tests/` prefix)
- `sdk/tests/nonpayments/...` → @example/quality (condition b applies)
- `sdk/src/other/models/file.py` → @example/sdk-tooling (condition e matches)
- `sdk/src/other/file.txt` → @example/core (default case)

### Condition Evaluation Order
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to @example/payments.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to @example/quality.
3. **Check for generated/v2/models**: If any directory is `generated`, `v2`, or `models` at any depth, assign to @example/sdk-tooling.
4. **Default**: If none apply, use @example/core.

## References
Consult a linked note when applicable to the current path.

[Condition Evaluation Order](references/condition-evaluation.md): Detailed examples of how conditions a-e interact
[Classification Evidence](references/classification-evidence.md): Concrete path examples and rule applications


## File references/classification-evidence.md

---
name: classification-evidence
description: Detailed examples of condition evaluation
---

## Condition Evaluation Examples

### Condition a Priority
Paths starting with:
- `sdk/src/payments/` → @example/payments
- `sdk/tests/payments/` → @example/payments

**Even if containing**:
- `v2/`
- `generated/`
- `models/`
- `.py` files

### Condition b Priority
Paths starting with `sdk/tests/` but **not** immediately followed by `payments/` → @example/quality

### Conditions c/d/e
Any directory containing:
- `generated/`
- `v2/`
- `models/`

**Only if**:
- Condition a and b are false

### Default
All other paths → @example/core


## File references/condition-evaluation.md

```markdown
# Condition Evaluation Order

## Priority Rules
1. **Condition a** takes precedence over all others when satisfied.
   - Example: `sdk/tests/payments/...` → @example/payments
2. **Condition b** only applies if a is false.
3. **Conditions c/d/e** are checked last, but any match overrides default.

## Example Paths
- `sdk/src/payments/v1/...` → a is true → @example/payments
- `sdk/tests/nonpayments/...` → a false, b true → @example/quality
- `sdk/src/generated/models/...` → c and e true → @example/sdk-tooling
```

