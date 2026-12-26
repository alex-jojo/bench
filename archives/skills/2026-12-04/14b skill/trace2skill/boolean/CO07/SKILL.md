# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename
2. Check condition a: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`? If true, assign @example/payments
3. If a is false, check condition b: Does the path start with `sdk/tests/`? If true, assign @example/quality
4. If neither a nor b apply, check for any depth occurrence of generated, v2, or models directories AND filename ends with `.py` (conditions c/d/e/f) → assign @example/sdk-tooling
5. Default to @example/core if no conditions match
6. Ignore filename extensions and file business purpose

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Evaluation Order
1. Always check condition a first: `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
2. Only evaluate condition b (sdk/tests/) if a is false → @example/quality
3. Only evaluate conditions c/d/e (generated/v2/models) AND f (.py) if a and b are false → @example/sdk-tooling
4. Default to @example/core if no conditions match

### Common Failure Patterns
- Misapplying condition order by evaluating payments directory (a) after generated/models (c/d/e)
- Focusing on .py extension despite explicit rule to ignore it
- Failing to scan all directory levels for generated/models/v2
- Incorrectly mapping non-.py test paths to @example/payments (conflicting rule removed)

### Success Cases
- `sdk/src/payments/v1/generated/models/refund.ts` → @example/payments (condition a takes precedence)
- `sdk/tests/other/...` → @example/quality (condition b applies)
- `generated/models/file.py` → @example/sdk-tooling (conditions c/e/f match)
- `sdk/src/other_module/file.py` → @example/core (no conditions match)

## References
Consult a linked note when applicable to the current path.

[classification-evidence.md](references/classification-evidence.md) - Detailed examples of condition evaluation order and edge cases
[condition-team-mapping.md](references/condition-team-mapping.md) - Explicit condition-to-team mappings
[condition-evaluation.md](references/condition-evaluation.md) - Detailed evaluation sequence rules


## File references/classification-evidence.md

---
name: classification-evidence
description: Examples of correct condition evaluation order
---
## Condition Priority Examples

### Case 1: `sdk/src/payments/models/file.py`
- Matches condition a (payments directory) → @example/payments

### Case 2: `sdk/tests/payments/v2/test.py`
- Matches condition a (payments directory) → @example/payments

### Case 3: `sdk/tests/other/generated/models/file.py`
- Matches condition b (sdk/tests/) → @example/quality

### Case 4: `generated/models/file.py`
- Matches conditions c/d/e (generated/models) AND f (.py) → @example/sdk-tooling

### Case 5: `sdk/src/other_module/file.py`
- No conditions match → @example/core

## File references/condition-evaluation.md

## Condition Evaluation Order

### Priority Sequence
1. **Condition a**: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. **Condition b**: If a is false, check if path starts with `sdk/tests/`
3. **Conditions c/d/e + f**: If a and b are false, check for any depth occurrence of generated/v2/models AND filename ends with .py
4. **Default**: Assign to @example/core if no conditions match

## File references/condition-team-mapping.md

```markdown
# Condition-Team Mapping

## Evaluation Order
1. **Condition a** (payments directory) → @example/payments
2. **Condition b** (sdk/tests/) → @example/quality
3. **Conditions c/d/e + f** (generated/v2/models + .py) → @example/sdk-tooling
4. **Default** → @example/core

## Examples
- `sdk/src/payments/...` → payments
- `sdk/tests/...` → quality
- `generated/v2/models/file.py` → sdk-tooling
- `sdk/src/other_module/file.py` → core

