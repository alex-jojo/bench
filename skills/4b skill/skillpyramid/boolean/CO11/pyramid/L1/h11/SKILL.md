---
name: CO-co11-h11
description: |
  Delegates file path team determination to the shared skill `determine-team-by-path-conditions`.
---

# Determine Team for Test Files

## Purpose
Delegates file path team determination to the shared skill `determine-team-by-path-conditions` for test files.

## When to Use
- When evaluating test file paths to determine ownership team
- When implementing path-based team assignment logic for test files
- When needing to delegate team determination to a reusable capability

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/orders/v1/generated/models/dispatch.test.ts`)
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: evaluating test file path | provides: team determination based on path conditions]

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
