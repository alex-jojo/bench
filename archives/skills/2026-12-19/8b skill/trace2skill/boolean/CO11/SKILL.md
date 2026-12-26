# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components. The last component is the filename.
2. Check conditions in order: a → b → c/d/e. For conditions c, d, e, check all directory components at any depth.
3. Use the first true condition. If multiple conditions match, use the default team.
4. Always verify against CODEOWNERS policy for ambiguous cases.
5. If no conditions match, default to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
- **Condition a** (payments directory): Always check first. Example: `sdk/src/payments/v2/...` → @example/payments.
- **Condition b** (sdk/tests path): Check after a. Example: `sdk/tests/payments/test_file.py` → @example/quality.
- **Conditions c/d/e** (generated/v2/models): Check last. Example: `sdk/src/models/file.py` → @example/sdk-tooling.
- **Condition f** (filename ends with .py): Final fallback. Example: `sdk/src/orders/file.py` → @example/core.

### Validation Steps
1. Verify conditions in order: a → b → c/d/e → f.
2. Ensure higher-priority conditions (a/b) do not override lower ones by verifying all directory components.
3. Map conditions explicitly to teams to avoid assumptions.
4. Exact filename matches (e.g., `file.py`) are required for condition f.

### Success Patterns
- 'v2' directories (condition d) reliably map to @example/sdk-tooling when no higher-priority conditions apply.
- 'payments' directory (condition a) immediately after 'sdk/src/' or 'sdk/tests/' determines @example/payments ownership.
- 'sdk/tests/' prefix (condition b) is a high-priority shortcut for @example/quality.
- Filename patterns (condition f) are only used as a final fallback.

## References
Consult a linked note when applicable to the current path.

- [classification-evidence](references/classification-evidence.md)


## References

## classification-evidence.md
Guidance on handling overlapping conditions and default team selection.

## File references/classification-evidence.md

## Classification Evidence
When paths meet multiple conditions (e.g., `sdk/tests/payments/models/file.py` matches a, b, e), the default team is selected to prevent conflicting ownership claims. Always defer to the default when ambiguity persists.

