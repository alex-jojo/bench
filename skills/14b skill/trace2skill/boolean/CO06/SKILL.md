# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on '/' and identify the filename.
2. Check conditions in this order:
   a. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
   b. If the path starts with `sdk/tests/` (but not under `payments/`), assign `@example/quality`.
   c. If any directory component is `generated`, `v2`, or `models` (at any depth) AND the filename ends with `.py`, assign `@example/sdk-tooling`.
   d. Default to `@example/core` if none apply.

### Critical Rules
- Condition a takes absolute precedence over deeper directories (e.g., `sdk/src/payments/v2/...` → `@example/payments` despite `v2`).
- File extensions like `.py` only influence condition c when paired with `generated`, `v2`, or `models`.
- Do not infer teams from filenames (e.g., `test_`, `codec`, `.ts`).

## Repository Evidence
Use observations from this repository to guide the choice.

- Paths starting with `sdk/tests/` are owned by `@example/quality` (condition b) unless under `payments/` (condition a).
- Example: `sdk/src/payments/v2/models/refund.py` → `@example/payments` (condition a overrides `v2`/`.py`).
- Example: `sdk/src/orders/v2/generated/models/dispatch.ts` → `@example/core` (no `.py`, so condition c fails).
- Example: `sdk/src/generated/models/file.py` → `@example/sdk-tooling` (condition c matches `generated` + `.py`).
- Example: `sdk/tests/payments/api.py` → `@example/payments` (condition a applies to `tests/` as well).
- Example: `sdk/src/v3/api.ts` → `@example/core` (no condition matches).

### Condition-to-Team Mapping
| Condition | Team Assignment |
|----------|----------------|
| a (exact 'payments' directory) | @example/payments |
| b (path starts with 'sdk/tests/') | @example/quality |
| c/d/e + .py (any generated/v2/models directory) | @example/sdk-tooling |
| Default | @example/core |

## References
Consult a linked note when applicable to the current path.

[Condition-Team Mapping](references/classification-mapping.md): Detailed rules for associating conditions with teams.


## File references/classification-mapping.md

---
name: classification-mapping
description: Explicit mapping between conditions and teams
---

## Condition-Team Associations

| Condition | Team             | Notes                                  |
|---------|------------------|----------------------------------------|
| a       | @example/payments| Directory immediately after sdk/src/ or sdk/tests/ is exactly payments |
| b       | @example/quality | Path starts with sdk/tests/            |
| c/d/e + .py | @example/sdk-tooling | Nested generated/v2/models directories present and file ends with .py |
| Default | @example/core    | No conditions met                     |

