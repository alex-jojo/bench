---
name: CO-co11-h02
description: |
  Delegate test-related path evaluation to shared priority hierarchy for @example/sdk-tooling assignment.
---

# Path-to-Team Mapping for SDK Test Files

## Purpose
Delegate team assignment for `sdk/tests/` paths containing `generated`, `v2`, or `models` directories and `.py` files using the shared priority hierarchy.

## When to Use
When evaluating file paths that start with `sdk/tests/` and include `generated`, `v2`, or `models` directories at any depth with `.py` filenames.

## Inputs / Expected Context
- File path starting with `sdk/tests/`
- Presence of `generated`, `v2`, or `models` in any directory component
- Filename ending with `.py`

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: path starts with sdk/tests/ and contains generated/v2/models + .py | provides: team assignment for test-related paths]

## Verification
Confirm that paths like `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` correctly map to `@example/sdk-tooling` via the shared priority hierarchy, overriding other conditions like `payments` directory checks.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`
- Requires `.py` extension for `@example/sdk-tooling` assignment
- Relies on the shared priority hierarchy to resolve conflicts with `payments` directories

## Output
Team label `@example/sdk-tooling` for qualifying paths, or fallback labels from the shared hierarchy if conditions are not met.
