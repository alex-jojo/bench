---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition 'a' first**: Verify if the path contains 'sdk/src/payments/' or 'sdk/tests/payments/' as the immediate directory after 'sdk/src/' or 'sdk/tests/'. If true, map to @example/payments.
2. **Check condition 'b' next**: If the path starts with 'sdk/tests/', map to @example/quality.
3. **Check condition 'c/d/e' last**: If any directory component is 'generated', 'v2', or 'models' (at any depth), map to @example/sdk-tooling.
4. **Default**: If none apply, map to @example/sdk-tooling if the filename ends with '.py'; otherwise, map to @example/core. Always prioritize earlier conditions in this order.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
1. **Condition a** takes precedence: For paths starting with `sdk/src/` or `sdk/tests/`, check if the immediate next directory is exactly `payments` (e.g., `sdk/src/payments/file.py`). This overrides condition b.
2. **Condition b** applies only if condition a is false: Paths starting with `sdk/tests/` (e.g., `sdk/tests/orders/file.py`) map to `@example/quality`.
3. **Condition c/d/e** applies if conditions a/b are false: Check for `generated`, `v2`, or `models` directories at any depth (e.g., `sdk/src/orders/generated/file.py`).
4. **Default**: Files ending with `.py` (e.g., `sdk/src/payments/file.py`) map to `@example/sdk-tooling`; all other files map to `@example/core`.

⚠️ Note: `generated` directories never override condition a for SDK source paths.

### Directory Inspection
- Split the path into components. For paths in `sdk/src/` or `sdk/tests/`, the **immediate next directory** must be `payments` (e.g., `sdk/src/payments/file.py` satisfies a, but `sdk/src/orders/file.py` does not).

### Example
For `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`, condition a is true first (immediate directory after `sdk/tests/` is `payments`), mapping to `@example/payments`.

## References
Consult a linked note when applicable to the current path.

Condition Evaluation Guide - Detailed breakdown of prioritized condition checking process
