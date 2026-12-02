# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, map to @example/payments.
2. If condition a fails, check if the path starts with `sdk/tests/` (condition b). If true, map to @example/quality.
3. If conditions a/b fail, scan all directory components for `generated`, `v2`, or `models` (conditions c/d/e). If true, map to @example/sdk-tooling.
4. If all fail, default to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

### Priority Rules
1. **Condition a takes precedence**: For paths starting with `sdk/tests/` or `sdk/src/`, check if the immediate directory after is exactly `payments` (e.g., `sdk/tests/payments/`). This determines ownership as @example/payments before evaluating other conditions.
2. **Ignore file extensions**: Filename extensions like `.py` or `.test.ts` are irrelevant to team ownership. Focus solely on directory structure.
3. **Check all directories**: Even if condition a is satisfied, verify if deeper directories like `v2` or `models` could override ownership rules.

### Critical Check for Payments Module
When evaluating paths starting with `sdk/tests/payments`, **check condition a first** to identify the immediate directory after `sdk/tests/`. Split the path into components precisely, ensuring that directories like `payments` are recognized before deeper folders like `v1` or `v2`.

### Example
For `sdk/src/payments/v1/generated/models/refund.ts`:
- Split into [`sdk`, `src`, `payments`, `v1`, `generated`, `models`, `refund.ts`]
- Condition a matches (`payments` after `sdk/src`), so team is @example/payments. Ignore `generated`/`models`.

## References
Consult a linked note when applicable to the current path.


## References

### [directory-priority.md](references/directory-priority.md)
Explains how directory components like `generated` or `models` take precedence over filename patterns when determining team ownership.

## File references/directory-priority.md

## Directory Priority Over Filename Patterns
When evaluating ownership:
1. Check if the path contains `generated`, `models`, or `v2` at any depth (these override filename patterns).
2. If no such directory exists, check if the path starts with `sdk/tests/`.
3. If neither, use the directory immediately after `sdk/src/` or `sdk/tests/` to determine ownership.

Filename extensions (e.g., `.py`) are only considered if no directory-level rules apply.

