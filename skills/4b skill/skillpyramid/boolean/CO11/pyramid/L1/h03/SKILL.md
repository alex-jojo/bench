---
name: CO-co11-h03
description: |
  Delegates team determination to a shared path evaluation skill
---

# Determine Team for Test Files

## Purpose
Delegates team determination to a shared path evaluation skill for test files

## When to Use
- When evaluating test file paths for team assignment
- When implementing test-specific team determination logic
- When needing to reuse path evaluation capabilities

## Inputs / Expected Context
- File path string
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: evaluating test file paths | provides: team assignment based on path conditions]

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
The correct team label for the file path based on the first true condition in the ordered evaluation rules
