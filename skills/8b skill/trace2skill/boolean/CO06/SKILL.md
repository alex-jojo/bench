# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: For paths starting with `sdk/src/` or `sdk/tests/`, identify the immediate subdirectory (e.g., `payments`) and assign `@example/payments` if it matches.
2. **Verify root prefixes**: Confirm the path starts with `sdk/src/` (use condition a) or `sdk/tests/` (use condition b). Never assume `sdk/tests/` without explicit confirmation.
3. **Evaluate remaining conditions**: If condition a is not satisfied, check condition b (path starts with `sdk/tests/`). If not, check for any directory component being `generated`, `v2`, or `models` at any depth.
4. **Default fallback**: If all conditions fail, assign to `@example/core` for SDK implementation files.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Order
1. **Condition a**: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/file.py` ➡️ `@example/payments`).
2. **Condition b**: If condition a fails, check if path starts with `sdk/tests/` (e.g., `sdk/tests/unit_tests.py` ➡️ `@example/quality`).
3. **Conditions c/d/e**: If neither a nor b apply, check for `generated`, `v2`, or `models` directories at any depth (e.g., `sdk/src/generated/models/file.py` ➡️ `@example/sdk-tooling`).
4. **Default**: If none apply, use `@example/core` for non-SDK files (e.g., `README.md`).

⚠️ Always verify all directory components at every level for generated/v2/models before assuming ownership based on filename or immediate directory structure.

## References
Consult a linked note when applicable to the current path.

[Path Analysis Guide](references/path-analysis.md) explains how to systematically evaluate all path components for hidden directories like `generated`, `v2`, or `models`.


## File references/path-analysis.md

## Path Analysis Guide
Check all directory components for `generated`, `v2`, or `models` at any depth. These satisfy conditions c/d/e regardless of parent directories. Always prioritize condition a (payments directory) before evaluating other rules.

