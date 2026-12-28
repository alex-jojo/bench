---
name: CO-co11-h14
description: |
  Delegates team determination to a reusable path evaluation skill
---

# Determine Team for Payments Paths

## Purpose
Delegates team determination to a reusable path evaluation skill for payments-related files

## When to Use
- When evaluating file paths in the payments module
- When needing to follow standardized team assignment rules
- When implementing path-based team determination logic

## Inputs / Expected Context
- File path string
- Standard path evaluation conditions (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: file path starts with sdk/src/payments/ | provides: path-based team determination]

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
The correct team label for the file path based on the first true condition in the ordered evaluation rules
