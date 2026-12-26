# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
## Routing Procedure
1. Split the path on `/` and identify the filename.
2. Check if the filename ends with `.py` (condition f). If not, default to `@example/core`.
3. Evaluate conditions in this strict order: a → b → (c OR d OR e) → default.
4. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` and ignore all other path components.
5. **Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.
6. **Conditions c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
7. **Default**: Assign `@example/core` if none of the above apply.
8. Always prioritize earlier conditions even if later ones also match.
9. For condition a, check the immediate directory after `sdk/src/` or `sdk/tests/` and ignore deeper components, file extensions, or filename content.

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Path Rules
- **Condition a precedence**: When `sdk/src/payments/` or `sdk/tests/payments/` is present, no other conditions override this.
- **Depth irrelevance**: Directories deeper than the immediate `payments` folder (e.g., `v2/custom/codecs/`) have no impact on condition a.
- **Filename neutrality**: File extensions (`.ts`, `.py`, etc.) and specific filenames do not influence team assignment unless they trigger condition f.

### Critical Path Examples
- `sdk/src/payments/v2/...` → `@example/payments` (condition a takes priority over v2)
- `sdk/tests/payments/models/...` → `@example/payments` (condition a applies despite models directory)
- `sdk/src/other/v2/models/...` → `@example/sdk-tooling` (conditions c/d/e apply)
- `sdk/src/other/...` → `@example/core` (no conditions match)
- `sdk/tests/orders/v1/generated/models/dispatch.test.ts` → `@example/core` (filename `.ts` invalidates condition f)
- `docs/README.md` → `@example/core` (no conditions match)
- `sdk/src/generated/v2/models/file.py` → `@example/sdk-tooling` (conditions c/d/e apply with `.py` extension)
- `sdk/tests/payments/api_test.py` → `@example/payments` (condition a applies despite `.py` extension)

## References
Consult a linked note when applicable to the current path.

[Classification Evidence](references/classification-evidence.md) - Unified condition-to-team mappings, evaluation rules, and error case analysis.


## File references/classification-evidence.md

---
name: classification-evidence
description: Unified examples of condition-to-team mappings, evaluation rules, and error case analysis
---

## Condition-to-Team Mapping Table

| Condition | Path Pattern | Team Assignment | Notes |
|---------|--------------|-----------------|-------|
| a       | `sdk/src/payments/...` or `sdk/tests/payments/...` | `@example/payments` | Immediate directory after `sdk/src/` or `sdk/tests/` must be `payments` |
| b       | Starts with `sdk/tests/` (any depth) | `@example/quality` | Applies even if deeper components match other conditions |
| c/d/e   | Contains `generated`, `v2`, or `models` at any depth | `@example/sdk-tooling` | Any directory component at any depth matches |
| Default | All other paths | `@example/core` | No conditions match or filename does not end with `.py` |

## Evaluation Examples

### Example 1: `sdk/src/payments/api.py`
- **Condition a** applies (`payments` after `sdk/src/`)
- **Team**: `@example/payments`

### Example 2: `sdk/tests/unit/models/test.py`
- **Condition b** applies (`sdk/tests/` prefix)
- **Team**: `@example/quality`

### Example 3: `sdk/src/generated/v2/models/file.py`
- **Conditions c, d, e** apply (`generated`, `v2`, `models`)
- **Team**: `@example/sdk-tooling`

### Example 4: `docs/README.md`
- **No conditions** apply
- **Team**: `@example/core`

### Example 5: `sdk/tests/orders/v1/generated/models/dispatch.test.ts`
- **Condition b** applies (`sdk/tests/` prefix)
- **Conditions c, e** apply (`generated`, `models`)
- **Team**: `@example/core` (filename `.ts` invalidates condition f)

### Incorrect Application (Batch H04)
**Path:** `sdk/src/payments/v2/api.py`
- **Agent Mistake:** Focused on `v2` directory instead of checking condition a first
- **Correct Team:** `@example/payments` (condition a takes precedence)

### Correct Application (Batch H08)
**Path:** `sdk/tests/payments/api_test.py`
- **Condition a** applies (`payments` after `sdk/tests/`)
- **Team:** `@example/payments` (condition a takes precedence over `.py` extension)

### Correct Application (Batch H12)
**Path:** `sdk/src/core/utils.ts`
- **No conditions** apply (filename `.ts` invalidates condition f)
- **Team:** `@example/core`

