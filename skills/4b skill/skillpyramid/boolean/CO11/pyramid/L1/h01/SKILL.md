---
name: CO-co11-h01
description: |
  Delegates team determination to a reusable path evaluation skill for file ownership assignment.
---

# CO-co11-h01: File Team Determination

## Purpose
Delegates file path analysis to a reusable skill to determine the correct team ownership.

## When to Use
- When needing to determine team ownership from file paths
- When implementing path-based team assignment logic
- When reusing standardized path evaluation capabilities

## Inputs / Expected Context
- File path string
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: evaluating file path for team assignment | provides: team label based on path conditions]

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
