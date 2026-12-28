---
name: CO-co11-h05
description: |
  Delegates team determination to a reusable path evaluation skill for test files.
---

# Determine Team for Test Files

## Purpose
Delegates team assignment to a reusable path evaluation skill for test file paths.

## When to Use
- When evaluating file paths in the `sdk/tests/` directory
- When needing to determine ownership team for test files
- When implementing path-based team assignment logic

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`)
- Reusable path evaluation skill (determine-team-by-path-conditions)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: file path evaluation | provides: team assignment]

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
