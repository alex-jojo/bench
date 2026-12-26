# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename
2. Check condition a: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`
3. Check condition b: If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign to `@example/quality`
4. Check conditions c/d/e: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`
5. If none match, use default `@example/core`
6. NEVER assume ownership based on partial path prefixes without completing full condition checks

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Failure Patterns
- **Misapplied condition a**: Paths like `sdk/tests/orders/...` were incorrectly classified under `@example/payments` by assuming `sdk/tests/` automatically satisfies condition a. Always verify the *immediate* directory after `sdk/src/` or `sdk/tests/` is `payments`.
- **Skipped ordered evaluation**: Agents bypassed condition b (`sdk/tests/` prefix) and directly applied condition a. Conditions must be evaluated sequentially, with the first true condition taking precedence.
- **Filename/business logic bias**: Ownership decisions must exclude filename content (e.g., `.py`, test file purpose) and focus solely on path structure.
- Example: `sdk/tests/payments/v2/generated/models/test_refund.py` must trigger condition a (immediate `payments` directory) and map to `@example/payments`, not `@example/quality`.
- Example: `sdk/src/generated/v2/models/file.py` contains `generated`/`v2`/`models` → maps to `@example/sdk-tooling`.
- Example: `sdk/src/orders/v2/custom/models/dispatch.py` contains `v2`/`models` → maps to `@example/sdk-tooling`.
- Always follow a → b → c/d/e evaluation order
- Avoid mapping 'sdk/src' directly to `@example/sdk-tooling`
- Default ownership (`@example/core`) is only valid when all conditions explicitly fail

## References
Consult a linked note when applicable to the current path.

[Classification Evidence](references/classification-evidence.md) - Explicit condition-team mappings and examples
[Path Interpretation Rules](references/path-evaluation.md) - Detailed condition definitions, evaluation order, and team mappings


## File references/classification-evidence.md

---
name: classification-evidence
description: Explicit mapping of path features to teams
---
## Condition-to-Team Mapping
| Condition | Team Assignment | Example Path Component |
|----------|-----------------|------------------------|
| a (payments directory) | `@example/payments` | `sdk/src/payments/` |
| b (test path) | `@example/quality` | `sdk/tests/` |
| c/d/e (generated/v2/models) | `@example/sdk-tooling` | `generated/models/` |
| Default | `@example/core` | `lib/utils.py` |

## File references/path-evaluation.md

---
name: path-evaluation
description: Detailed rules for evaluating file paths against ownership conditions
---

## Condition Evaluation Order

1. **Condition a** (Payments Module):
   - Path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - Example: `sdk/src/payments/v2/models/` → matches a
   - Ignore later `payments/` directories: `sdk/src/other/payments/` → does **not** match a

2. **Condition b** (Test Files):
   - Path starts with `sdk/tests/` but **not** `sdk/tests/payments/`
   - Example: `sdk/tests/auth/` → matches b → team `@example/quality`

3. **Conditions c/d/e** (Generated/v2/Models):
   - Any directory component matches `generated`, `v2`, or `models` at any depth
   - Example: `sdk/src/generated/` → matches c → team `@example/sdk-tooling`
   - `sdk/src/models/` → matches e → team `@example/sdk-tooling`

4. **Default** (Core Team):
   - Fallback for all other paths → team `@example/core`

## Team Mappings
- **a** → `@example/payments`
- **b** → `@example/quality`
- **c/d/e** → `@example/sdk-tooling`
- **Default** → `@example/core`

## Notes
- Filenames (e.g., `.py`) are **not** used for team assignment in conditions a, b, or c/d/e.
- Only structural patterns (directories) determine team ownership.

