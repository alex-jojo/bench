---
name: CO-co11-h02
description: |
  Determines the correct team for a file path by delegating to a reusable path evaluation skill.
---

# Determine Team for Test Paths

## Purpose
Delegates path-based team determination to a reusable capability following the correct condition evaluation order.

## When to Use
- When evaluating test file paths to determine ownership team
- When implementing test-specific path analysis logic
- When needing to reuse standardized path evaluation rules

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`)
- Ordered evaluation rules (a → b → c → d → e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: path starts with sdk/tests/ | provides: team determination based on path structure]

## Verification
- Confirm team assignment matches the first true condition in the ordered evaluation
- Validate that conditions are checked in the specified order (a → b → c → d → e)
- Ensure that the team label matches the correct team for the path

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e)
- The team label must be one of the allowed options
- The path must be a valid string path
- The evaluation must be deterministic based on the path structure

## Output
The correct team label for the file path based on the first true condition in the ordered evaluation rules.
