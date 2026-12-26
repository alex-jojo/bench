# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/`, identify the filename.
2. Check conditions in strict order:
   a. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → @example/payments
   b. If the path starts with `sdk/tests/` (but not satisfying a) → @example/quality
   c. If any directory component is `generated`, `v2`, or `models` AND filename ends with `.py` → @example/sdk-tooling
   d. Default → @example/core
3. Submit the first matching team in JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

### Evaluation Order Rules
1. **Condition a priority**: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/...`). This maps to @example/payments and overrides all other conditions.
2. **Condition b**: If the path starts with `sdk/tests/` but does not satisfy condition a, map to @example/quality.
3. **Generated/v2/models**: If none of the above, check for any depth occurrence of `generated`, `v2`, or `models` directories. These map to @example/sdk-tooling.
4. **Python files**: If no directories match and filename ends in `.py`, map to @example/core.
5. **Default**: Otherwise, use @example/core.

### Critical Evaluation Rules
- Paths like `sdk/tests/payments/...` must trigger condition a, overriding later components like `generated` or `models`.
- For condition c/d/e + f, verify all components simultaneously (e.g., `generated/.../file.py` satisfies both c and f).
- Example: Path `sdk/tests/payments/transaction_test.py` satisfies condition a directly. The presence of `tests` in the path should not override this rule.

### Examples
- `sdk/src/payments/api.py` → @example/payments (condition a)
- `sdk/tests/checkout/models.py` → @example/quality (condition b)
- `generated/v2/models/file.py` → @example/sdk-tooling (condition c/d/e + f)
- `sdk/src/orders/file.txt` → @example/core (default)
- `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → @example/quality (condition b, filename not `.py`)
- `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` → @example/core (no condition a/b, but condition c/d/e + f fails due to `.py`)

## References
Consult a linked note when applicable to the current path.

- [Edge Case Patterns](references/edge-case-patterns.md): Detailed examples of nested paths, conflicting conditions, and filename exceptions.
- [Condition-to-Team Mapping](references/condition-mapping.md): Explicit mapping of conditions to teams for clarity
- [Classification Examples](references/classification-evidence.md): Concrete examples of condition evaluation order


## File references/classification-evidence.md

---
name: classification-evidence
description: Concrete examples of condition evaluation order
---

## Critical Evaluation Order Examples

**Example 1: Payments Module**
Path: `sdk/tests/payments/v2/generated/models/test_refund.py`
- Condition a: ✅ Directory after `sdk/tests/` is `payments`
- Outcome: @example/payments (condition a takes precedence)

**Example 2: Generated Code**
Path: `sdk/src/core/generated/models/user.py`
- Condition a: ❌ Not applicable (directory after `sdk/src/` is `core`)
- Condition c: ✅ Contains `generated`
- Outcome: @example/sdk-tooling (condition c applies)

**Example 3: Test Files**
Path: `sdk/tests/auth/v2/models/test_token.py`
- Condition a: ❌ Directory after `sdk/tests/` is `auth`
- Condition b: ✅ Starts with `sdk/tests/`
- Outcome: @example/quality (condition b applies)

## File references/condition-mapping.md

```markdown
# Condition-to-Team Mapping

| Condition | Team Assignment |
|----------|------------------|
| a (payments directory) | @example/payments |
| b (sdk/tests/) | @example/quality |
| c OR d OR e AND f | @example/sdk-tooling |
| Default | @example/core |
```

## File references/edge-case-patterns.md

---
name: edge-case-patterns
description: Examples of complex path scenarios and their correct classifications
---

### Common Edge Cases

**Case 1**: `sdk/src/payments/api.py`  
- Matches **Condition a** → `@example/payments`

**Case 2**: `sdk/tests/payments/test_utils.py`  
- Matches **Condition a** (not b) → `@example/payments`

**Case 3**: `sdk/tests/checkout/models.py`  
- Matches **Condition b** → `@example/quality`

**Case 4**: `generated/v2/models/file.py`  
- Matches **Condition c/d/e + f** → `@example/sdk-tooling`

**Case 5**: `sdk/src/orders/file.txt`  
- No matching conditions → Default to `@example/core`

