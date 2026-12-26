# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify directory components.
2. Check condition **a** first: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` and stop further checks.
3. If condition **a** is false, check condition **b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. If neither a nor b apply, check for **generated**, **v2**, or **models** directories at any depth **AND** filename ends with `.py` (conditions c/d/e AND f). If true, assign to `@example/sdk-tooling`.
5. If none apply, default to `@example/core`.
6. Never evaluate multiple conditions simultaneously. Deeper directories cannot override condition a.

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Evaluation Order Examples
- `sdk/tests/payments/v2/generated/models/test_refund.py` → @example/payments (condition a takes precedence)
- `sdk/tests/other_module/models/file.py` → @example/quality (condition b applies after a is false)
- `sdk/src/payments/models/file.py` → @example/payments (condition a applies to src/payments)
- `sdk/src/other_module/generated/file.py` → @example/core (default after all conditions fail)

**Critical Failure Patterns**:
- **H05**: `sdk/src/orders/v2/...` misapplied condition a → validated against generated/v2/models
- **H09**: Misapplied `.py` files alone to @example/sdk-tooling without verifying generated/v2/models directories
- **H12**: `sdk/tests/payments/checkout.py` → @example/quality (condition b applies despite payments directory)
- **H14**: `sdk/src/core/utils.py` → @example/core (no conditions match)
- **H19**: `sdk/src/core/file.txt` → @example/core (filename not .py, no conditions match)

## References
Consult a linked note when applicable to the current path.

[Condition-Team Mapping Table](references/condition-team-mapping.md) - Detailed mapping of path patterns to teams
[Condition Evaluation Examples](references/condition-examples.md): Detailed breakdown of how each condition applies to different path patterns
[Condition Evaluation Order](references/condition-evaluation.md): Detailed rules for sequential condition checking and directory validation
[Classification Evidence](references/classification-evidence.md) - Examples of condition evaluation patterns
[Condition Mapping Table](references/condition-mapping.md) - Fact-to-condition mapping


## File references/classification-evidence.md

---
name: classification-evidence
description: Examples of condition evaluation patterns
---

## Critical Evaluation Examples

### Correct Condition a Match
Path: `sdk/src/payments/api.py`  
✅ `payments` is the immediate directory after `sdk/src/` → @example/payments

### Incorrect Condition a Match
Path: `sdk/src/orders/v1/payments/model.py`  
❌ `payments` appears later but not immediately after `sdk/src/` → **not** condition a

### Condition b with Different Team
Path: `sdk/tests/orders/file.ts`  
→ Matches condition b (`sdk/tests/` prefix) but maps to @example/quality, not payments

### Condition c/d/e Match
Path: `sdk/src/generated/models/file.py`  
→ Contains `generated` and `models` AND .py → @example/sdk-tooling

### Default Case
Path: `sdk/src/core/utils.py`  
→ No conditions match → @example/core

## File references/condition-evaluation.md

---
name: condition-evaluation
description: Detailed rules for evaluating path conditions in order
---

## Evaluation Order Rules

1. **Strict Sequential Evaluation**
   - Always check condition a first (payments directory check)
   - If a is false, check condition b (sdk/tests/ prefix)
   - If neither applies, search for any occurrence of generated/v2/models directories at any depth AND filename ends with .py

2. **Directory Validation Checklist**
   - For condition a: Verify the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
   - For generated/v2/models: Check all directory components, not just immediate parent

3. **Filename Considerations**
   - Only use filename for condition f (.py check)
   - Ignore filename business purpose for condition a

4. **Fallback Behavior**
   - If no conditions match, default to @example/core
   - Never assume a condition is true based on partial path matches

## File references/condition-examples.md

---
name: condition-examples
description: Detailed examples of how each routing condition applies to file paths.
---

## Condition a: Immediate 'payments' directory
Applies to:
- `sdk/src/payments/...` → @example/payments
- `sdk/tests/payments/...` → @example/payments

## Condition b: Test paths
Applies to paths starting with `sdk/tests/` only if condition a is false:
- `sdk/tests/other_module/...` → @example/quality

## Conditions c/d/e: Generated/v2/models directories
Applies if any directory component (at any depth) matches AND filename ends with .py:
- `generated/.../file.py` → @example/sdk-tooling
- `v2/.../file.py` → @example/sdk-tooling
- `models/.../file.py` → @example/sdk-tooling

## Default
If none of the above apply:
- `sdk/src/other_module/file.txt` → @example/core

## File references/condition-mapping.md

```markdown
# Condition Fact Mapping

| Fact | Condition |
|------|-----------|
| Directory after sdk/src/ is 'payments' | a |
| Path starts with 'sdk/tests/' | b |
| Any 'generated' directory component | c |
| Any 'v2' directory component | d |
| Any 'models' directory component | e |
| Filename ends with .py | f |
```

## File references/condition-team-mapping.md

```markdown
# Condition-Team Mapping

| Condition Pattern | Team |
|------------------|------|
| a (payments directory) | @example/payments |
| b (sdk/tests/) | @example/quality |
| (generated/v2/models AND .py) | @example/sdk-tooling |
| None | @example/core |
```

