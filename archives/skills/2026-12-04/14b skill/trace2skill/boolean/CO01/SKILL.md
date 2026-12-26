# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename.
2. Check condition a: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` and stop further checks.
3. If condition a is not met, check condition b: If the path starts with `sdk/tests/`, assign `@example/quality`.
4. If neither a nor b applies, check for any occurrence of `generated`, `v2`, or `models` in the path (conditions c/d/e). Assign `@example/sdk-tooling` if any are present.
5. Default to `@example/core` if none of the above apply.

## Repository Evidence
Use observations from this repository to guide the choice.

- **Prioritize condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, this determines the team. Ignore filenames, deeper directories, and other conditions.
- **Order matters**: Always evaluate conditions in this sequence: a → b → (c/d/e). Only proceed to lower-priority conditions if higher ones are not met.
Example 1: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` → @example/payments (condition a applies)
Example 2: `sdk/src/payments/models/card.py` → @example/payments (condition a applies)
Example 3: `sdk/tests/generated/models/user.py` → @example/quality (condition b applies)
Example 4: `sdk/src/core/generated/models/user.py` → @example/sdk-tooling (conditions c/d/e apply)
Example 5: `docs/README.md` → @example/core (default case)
- `generated/models/file.py` satisfies c, d, e at any depth
- `sdk/src/payments/api.py` triggers condition a regardless of filename
- `sdk/tests/` prefix triggers condition b even with nested directories

## References
Consult a linked note when applicable to the current path.

[Classification Evidence](references/classification-evidence.md): Detailed examples of condition evaluation and edge cases.
[Classification Edge Cases](references/classification-edge-cases.md): Detailed examples of condition conflicts and resolution order.
[Condition-to-team mapping](references/condition-team-mapping.md): Detailed ownership rules for each condition outcome.
[Condition Evaluation Order](references/condition-evaluation.md): Explicit evaluation order for routing conditions.


## File references/classification-edge-cases.md

---
name: classification-edge-cases
description: Examples of condition conflicts and resolution order
---

## Edge Case Examples

### Example 1: Condition a overrides condition c/d/e
**Path**: `sdk/src/payments/generated/models/test.py`  
**Evaluation**:  
- Condition a is satisfied (`payments` directly after `sdk/src`).  
- **Team**: `@example/payments`.

### Example 2: Condition b overrides condition c/d/e
**Path**: `sdk/tests/other/generated/models/test.py`  
**Evaluation**:  
- Condition b is satisfied (`sdk/tests/` prefix).  
- **Team**: `@example/quality`.

### Example 3: Condition c/d/e applies when a and b are not met
**Path**: `sdk/src/other/generated/models/test.py`  
**Evaluation**:  
- Conditions a and b are not satisfied.  
- Conditions c (`generated`) and e (`models`) are present.  
- **Team**: `@example/sdk-tooling`.

## File references/classification-evidence.md

---
name: classification-evidence
description: Examples of condition evaluation for routing decisions
---

## Condition Evaluation Examples

### Example 1: Condition a applies
**Path**: `sdk/src/payments/v2/generated/codecs/refund_codec.py`  
**Evaluation**:  
- Condition a is satisfied (`payments` directly after `sdk/src`).  
- **Team**: `@example/payments`  
- **Ignore**: `v2`, `generated`, and `.py` suffix.

### Example 2: Condition b applies
**Path**: `sdk/tests/payments/models/test_refund.py`  
**Evaluation**:  
- Condition a is **not** satisfied (`payments` is not directly after `sdk/tests`).  
- Condition b is satisfied (`sdk/tests/` prefix).  
- **Team**: `@example/quality`.

### Example 3: Conditions c/d/e apply
**Path**: `sdk/src/core/generated/models/user.py`  
**Evaluation**:  
- Conditions a and b are not satisfied.  
- Conditions c (`generated`) and e (`models`) are present.  
- **Team**: `@example/sdk-tooling`.

### Example 4: Default case
**Path**: `docs/README.md`  
**Evaluation**:  
- None of a, b, or c/d/e apply.  
- **Team**: `@example/core`.

## File references/condition-evaluation.md

---
name: condition-evaluation
description: Explicit evaluation order for routing conditions
---

## Condition Priority Hierarchy

1. **Payments Module (a)**: Only applies if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Example: `sdk/src/payments/` → @example/payments.
2. **Tests Path (b)**: Only applies if no higher-priority condition matches. Example: `sdk/tests/other/file.py` → @example/quality.
3. **Generated/Models/v2 (c/d/e)**: Any directory component matching these takes precedence if no higher-priority condition applies. Example: `sdk/src/other/generated/models/file.py` → @example/sdk-tooling.

## Team Mapping
- @example/sdk-tooling: c/d/e conditions
- @example/payments: a condition
- @example/quality: b condition
- @example/core: default

## File references/condition-team-mapping.md

---
name: condition-team-mapping
description: Maps evaluated conditions to their corresponding ownership teams
---

## Condition-to-Team Mapping

| Condition | Team Assignment |
|---------|-----------------|
| a (payments directory) | @example/payments |
| b (tests path) | @example/quality |
| c/d/e (generated/v2/models) | @example/sdk-tooling |
| Default | @example/core |

**Evaluation Priority**: Conditions must be checked in the order a → b → c/d/e → default.

