---
name: CO-co11-h08
description: |
  Determines the team for a file path by delegating to a reusable path evaluation skill.
---

# Determine Team for Test Paths

## Purpose
Delegates file path team determination to a reusable skill that evaluates conditions in priority order.

## When to Use
- When assigning teams to test files based on path structure
- When implementing path-based team assignment logic
- When needing to reuse a standardized evaluation process

## Inputs / Expected Context
- File path string
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: evaluating test file paths | provides: ordered path team determination]
This skill delegates the team assignment process to the standardized path evaluation mechanism, which checks conditions in the specified order: a (sdk/tests/payments/), b (sdk/tests/), c (generated), d (v2), e (models), and defaults to core.

## Verification
- Confirm team assignment matches the first true condition in the ordered evaluation
- Validate that conditions are checked in the specified order
- Ensure that the team label matches the correct team for the path

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e)
- The team label must be one of the allowed options
- The path must be a valid string path
- The evaluation must be deterministic based on the path structure

## Output
The correct team label for the file path based on the first true condition in the ordered evaluation rules.
