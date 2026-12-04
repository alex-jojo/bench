# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
## Routing Procedure
1. Split the file path by '/' and identify the filename
2. Evaluate conditions in strict sequence:
   a. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
   b. If not, check if path starts with `sdk/tests/`
   c. If neither, scan all directory components at any depth for `generated`, `v2`, or `models`
   d. If none, check if filename ends with `.py`
3. Apply the first true condition's mapped team:
   - a → @example/payments
   - b → @example/quality
   - c/d/e → @example/sdk-tooling
   - d/f → @example/core
4. Use default `@example/core` if no conditions are satisfied
5. Never assume team ownership based on directory patterns without explicit rule validation

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Hierarchy
1. Always evaluate conditions in this strict sequence: **a → b → (c/d/e) → f**. If none apply, use the default team.
2. For conditions c, d, and e, scan **all directory components at any depth**, not just immediate parents.
3. Never assume team ownership based on directory names like `generated` or `models` without explicit rule support.

### Critical Evaluation Order
- **Example from H07**: A path containing `generated`, `v2`, `models` directories and `.py` extension triggered conditions c/d/e/f but was incorrectly classified under condition a. Always evaluate conditions in sequence: check a → b → then look for any c/d/e at any depth → finally check default.
- Paths starting with `sdk/tests/` (condition b) directly map to @example/quality. This takes precedence over generated/v2/models/.py patterns unless explicitly overridden by a higher-priority condition.
- Systematically validate each condition in order. For example, a path like `sdk/tests/payments/test.py` must first trigger condition b (@example/quality) before considering generated/models/.py patterns.

### Critical Priority Rules
- **Condition a takes precedence**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` must map to @example/payments immediately (e.g., `sdk/src/payments/v1/...` → @example/payments).
- **Ignore later path components**: Directories like `v1`, `codecs`, or `models` after the initial `payments` directory do not affect condition a evaluation.
- **Fallback validation**: Only use @example/core when all conditions (a, b, c, d, e, f) are explicitly false.

### Critical Path Pattern: `sdk/tests/payments/`
- **Instance H14** failed by ignoring `sdk/tests/payments/` and instead focusing on `.test.ts` extension and `generated` directory.
- **Correct approach**: Any path starting with `sdk/src/payments/` or `sdk/tests/payments/` must be classified as @example/payments immediately, without further evaluation.

### Critical Failure: Composite Conditions
- **Condition 3 requires both (c/d/e) and f**: Example: `generated/models/file.ts` fails because f is false despite c and e being true. Always validate composite conditions in sequence.

### Hierarchy Priority Pattern
- When `payments` appears directly under `sdk/src/` or `sdk/tests/`, it overrides nested `v2`/`tests` components (instance H05). Always evaluate higher-level directory matches first.

### Generated/v2/Models + .py Files
- Paths containing `generated`, `v2`, or `models` directories with `.py` files map to `@example/sdk-tooling` (observed in H17).

## References
Consult a linked note when applicable to the current path.

[Condition-Team Mapping](references/condition-team-mapping.md) - Explicit links between conditions and ownership teams


## File references/condition-team-mapping.md

```markdown
# Condition-Team Mapping

**Condition a** (payments directory) → @example/payments
**Condition b** (sdk/tests/) → @example/quality
**Condition c** (generated directory) → @example/sdk-tooling
**Condition d** (v2 directory) → @example/core
**Condition e** (models directory) → @example/sdk-tooling
**Condition f** (.py filename) → @example/core
**Default** → @example/core
```

