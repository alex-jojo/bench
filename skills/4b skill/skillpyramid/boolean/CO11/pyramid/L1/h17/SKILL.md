---
name: CO-co11-h17
description: |
  Delegates team determination to a reusable path evaluation skill
---

# Determine Team for Orders Paths

## Purpose
Delegates file path team determination to a reusable capability using ordered path evaluation rules

## When to Use
- When assigning teams to orders-related file paths
- When implementing path-based team assignment logic
- When needing to reuse standardized path evaluation

## Inputs / Expected Context
- File path string (e.g., sdk/src/orders/v2/custom/models/dispatch.py)
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: sdk/src/orders/* | provides: path-based team assignment]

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
