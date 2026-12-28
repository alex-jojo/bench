---
name: CO-co11-h18
description: |
  Determines the correct team for a file path by delegating to a reusable path evaluation skill.
---

# Determine Team for File Paths

## Purpose
Delegates file path analysis to a reusable skill to determine the correct team based on path structure.

## When to Use
- When evaluating file paths for team assignment
- When implementing path-based team determination logic
- When needing to reuse a standardized path evaluation process

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`)
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: evaluating file path | provides: team assignment based on path structure]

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
