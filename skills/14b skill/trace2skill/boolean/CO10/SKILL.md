# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename
2. Check conditions in this strict priority order:
   a. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign `@example/payments` unconditionally
   b. If the path starts with `sdk/tests/` (condition b), assign `@example/quality`
   c. If any directory component matches `generated`, `v2`, or `models` (conditions c/d/e), assign `@example/sdk-tooling`
3. Default to `@example/core` if none apply

*Filename extensions (e.g., .py) are irrelevant unless explicitly required by a condition*

## Repository Evidence
Use observations from this repository to guide the choice.

**H03 Case Study**: `sdk/tests/payments/v1/...` must trigger condition a despite containing `.test.ts` filename. The critical check is whether `payments` directly follows `sdk/tests/`.

### Evaluation Order Examples
| Path | Condition Match | Team |
|------|------------------|------|
| `sdk/tests/payments/test.py` | a (payments after sdk/tests/) | @example/payments |
| `sdk/src/payments/api.py` | a + f | @example/payments |
| `sdk/src/generated/models/file.py` | c + e | @example/sdk-tooling |

**Critical Failures**: H10 (skipped condition b check for `sdk/tests/` paths), H18 (incorrectly mapped `sdk/src/payments/v2/generated/` to @example/core instead of @example/payments). Always validate conditions sequentially.

**Success Cases**: `sdk/src/payments/v2/custom/codecs/refund_codec.ts` → @example/payments; `sdk/tests/orders/v1/...` → @example/quality.

## References
Consult a linked note when applicable to the current path.

[Condition-to-Team Mapping](references/condition-team-mapping.md) | [Evaluation Order Rules](references/evaluation-order.md) | [Classification Logic](references/classification-evidence.md)


## File references/classification-evidence.md

---
name: classification-evidence
---

## Path Evaluation Order

**Critical Rule**: Conditions must be evaluated in this strict sequence:

1. **Check for `sdk/tests/` prefix first** (condition b) → @example/quality  
   Example: `sdk/tests/payments/api.py` → satisfies b, not a

2. **Check for `payments` directory immediately after `sdk/src/` or `sdk/tests/`** (condition a) → @example/payments  
   Example: `sdk/src/payments/processor.py` → satisfies a

3. **Check for `generated`, `v2`, or `models` in any directory depth** (conditions c/d/e) → @example/sdk-tooling  
   Example: `sdk/src/generated/models/file.py` satisfies c and e

4. **Default to @example/core** only if none of the above apply.

**Failure Pattern**: H10 error occurred when the agent skipped step 1 and defaulted to @example/core. Always verify condition b first for test paths.

## File references/condition-team-mapping.md

```markdown
# Condition-to-Team Mapping

- **Condition a**: `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`
- **Condition b**: Path starts with `sdk/tests/` → `@example/quality`
- **Condition c/d/e**: Any directory contains `generated`, `v2`, or `models` → `@example/sdk-tooling`
- **Default**: None of the above → `@example/core`
```

## File references/evaluation-order.md

## Evaluation Order Rules

1. **Always check condition a first**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign @example/payments unconditionally.
2. **Only check condition b if a is false**: Paths starting with `sdk/tests/` but not following a should be evaluated for test-related teams.
3. **Ignore v2/models/generated unless a/b are false**: These directories only affect team assignment when conditions a and b are not met.
4. **Filename extensions are irrelevant**: .py, .ts, etc., have no impact on team assignment.

