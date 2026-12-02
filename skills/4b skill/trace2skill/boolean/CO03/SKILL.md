# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the path starts with `sdk/tests/` (condition b) → assign `@example/quality`.
2. If not, check if the directory immediately after `sdk/src/` is exactly `payments` (condition a) → assign `@example/payments`.
3. If not, check for any directory component being `generated` (c), `v2` (d), or `models` (e) at any depth. Assign `@example/sdk-tooling` for c, `@example/core` for d/e.
4. If none apply, use default `@example/core`.

**Condition order**: Always evaluate in sequence (a → b → c → d → e). Lower-priority conditions (like `generated`) do not override higher-priority ones (like `payments`).

## Repository Evidence
Use observations from this repository to guide the choice.

1. **Condition a takes precedence**: Check if path starts with `sdk/src/` and the immediate next directory is exactly `payments`. This determines the module regardless of other conditions.
2. **Directory structure order matters**: Evaluate conditions in strict order (a → b → c → d → e). Lower-priority conditions (like `generated`) do not override higher-priority ones (like `payments`).
3. **Keyword scanning**: For conditions c/d/e, scan all directory components for `models`, `generated`, or `v2` at any depth. Example: `sdk/src/models/` triggers `@example/payments`.
4. **Overlap examples**: `sdk/src/payments/v2/generated/` satisfies a and d but a is checked first. `sdk/tests/models/test.py` satisfies b and e but b is checked first.

## References
Consult a linked note when applicable to the current path.


## References

[-] [classification-evidence.md](references/classification-evidence.md): Detailed examples of condition overlaps and priority rules.

## File references/classification-evidence.md

### Condition Overlap Examples
- `sdk/src/payments/v2/generated/` → a (payments) and d (v2), but a is first.
- `sdk/tests/models/test.py` → b (tests) and e (models), but b is first.
- `generated/models/file.py` → c (generated) and e (models), but c is checked before e.
Always follow condition order, even if multiple apply.

