---
name: CO-co11-h07
description: |
  Determines the team for a file path by delegating to a reusable path evaluation skill.
---

# Determine Team for File Path

## Purpose
Delegates team determination to a reusable skill that evaluates file paths against ordered conditions.

## When to Use
- When needing to determine ownership team based on file path structure
- When implementing path-based team assignment logic
- When requiring a standardized evaluation of path conditions

## Inputs / Expected Context
- File path string
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: evaluating file path conditions | provides: team assignment based on path structure]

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
