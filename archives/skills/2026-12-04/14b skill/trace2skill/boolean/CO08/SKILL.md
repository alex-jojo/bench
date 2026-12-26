# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the file path by '/' and identify the filename
2. Check conditions in this order:
   a. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`
   b. If the path starts with `sdk/tests/`, assign to `@example/quality`
   c. If any directory component is `generated`, `v2`, or `models` (at any depth) **and** the filename ends with `.py`, assign to `@example/sdk-tooling`
3. If none of the above conditions are met, default to `@example/core`
4. Validate against the path interpretation rules in the task definition.

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Condition Logic
- Condition 3 requires **(c OR d OR e) AND f** simultaneously
- Example failure: Path `dispatch.ts` had `v2` and `models` (c/e true) but `.ts` extension (f false) invalidates Condition 3
- Always verify all components of composite conditions together

- `sdk/src/payments/` → `@example/payments`
- `sdk/tests/` prefix → `@example/quality`
- Any `generated/`, `v2/`, or `models/` directory with `.py` file → `@example/sdk-tooling`
- Default fallback → `@example/core`

### Observed Patterns
- Paths starting with `sdk/tests/payments/` → `@example/payments` (condition a)
- Files in `sdk/tests/` with `.py` extensions → `@example/quality` (condition b)
- Paths containing `v2`/`models` with `.py` → `@example/sdk-tooling` (conditions c/d/e AND f)
- Default to `@example/core` when no conditions apply

## References
Consult a linked note when applicable to the current path.

[classification-examples.md](references/classification-examples.md) - Detailed path examples for each condition
[Condition-Team Mapping Examples](references/classification-evidence.md)


## File references/classification-evidence.md

# Condition-Team Mapping Evidence

- **a**: `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`
- **b**: `sdk/tests/` (but not under payments) → `@example/quality`
- **c/d/e**: Any `generated/`, `v2/`, or `models/` directory with `.py` → `@example/sdk-tooling`
- **Default**: No matching condition → `@example/core`

### Validation Rules
- File extension checks must be exact (e.g., `.py` ≠ `.test.ts`)
- Focus on immediate directories after `sdk/src/` or `sdk/tests/` rather than nested components

## File references/classification-examples.md

# Classification Examples

- **@example/payments**: `sdk/src/payments/file.py`, `sdk/tests/payments/test_v2.py`
- **@example/quality**: `sdk/tests/non_payments/file.py`
- **@example/sdk-tooling**: `sdk/src/generated/models/file.py`, `sdk/tests/v2/file.py`
- **@example/core**: `sdk/src/non_payments/non_generated/file.txt`

