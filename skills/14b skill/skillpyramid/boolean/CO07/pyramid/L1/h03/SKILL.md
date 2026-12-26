---
name: CO-co07-h03
description: |
  **Skill:**
---

Use the shared `sdk-path-to-payments-team` rule to determine if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If not, fall back to checking if the path starts with `sdk/tests/` and ends with `.py` to label as `@example/payments`. This is supported by trajectory H03, where the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was correctly labeled as `@example/payments` under the original conditions.

# SDK Tests Py File to Payments Team Mapping

## Purpose
Determine the owning team for files in the `sdk/tests/` directory ending with `.py` when the `sdk-path-to-payments-team` rule does not apply.

## When to Use
When evaluating file ownership for paths that start with `sdk/tests/` but are not under the `payments` subdirectory.

## Inputs / Expected Context
- File path string to evaluate
- Context where `sdk-path-to-payments-team` has already been checked and does not apply

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team `@example/payments`]
2. If the shared rule applies, assign `@example/payments` and stop.
3. If not, check if the path starts with `sdk/tests/` and the filename ends with `.py`.
4. If both conditions are met, assign `@example/payments`.
5. Otherwise, consider other teams like `@example/quality` or `@example/core`.

## Verification
Confirm that the shared rule does not apply and that the path meets the fallback conditions (starts with `sdk/tests/` and ends with `.py`).

## Constraints / Guardrails
- Only applies when the `sdk-path-to-payments-team` rule does not match
- Does not consider generated files, versioned directories, or model files in this context
- Overrides all other potential team assignments for these paths only if the fallback conditions are met

## Output
Team label `@example/payments` if conditions are met, otherwise refer to other team determination rules
