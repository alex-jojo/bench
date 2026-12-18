---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition 'a' first**: Verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. This takes precedence over other conditions.
2. **Check condition 'b' next**: If the path starts with `sdk/tests/` and does not match condition 'a', assign to `@example/quality`.
3. **Check for 'generated', 'v2', or 'models' directories**: Scan all directory components for `generated`, `v2`, or `models` at any depth. These override lower-priority rules.
4. **Default**: If none apply, use `@example/core` for `.py` files (condition 'f').

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation
- **Condition 'a' (payments directory)** is prioritized over `sdk/tests/` (condition 'b') for SDK test paths. Example: `sdk/tests/payments/processor.py` → `@example/payments`.
- **Condition 'b'** applies only if condition 'a' fails. Example: `sdk/tests/unit_tests.py` → `@example/quality`.
- **Conditions 'c/d/e'** check all directory components at any depth. Example: `sdk/src/generated/models/file.py` → `@example/sdk-tooling`.
- **Default**: `@example/core` for `.py` files not matching above rules. Example: `file.py` → `@example/core`.

## References
Consult a linked note when applicable to the current path.

- Path Interpretation Rules: Detailed breakdown of directory structure analysis for all conditions
