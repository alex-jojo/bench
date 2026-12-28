---
name: CO-co11-h20
description: |
  Determines the team for a file path by delegating to a reusable path evaluation skill.
---

# CO-co11-h20: File Path Team Determination

## Purpose
Delegates file path team determination to a reusable capability that evaluates path conditions in order.

## When to Use
- When needing to determine the team for a file path based on directory structure
- When implementing path-based team assignment logic
- When reusing a standardized evaluation process for multiple files

## Inputs / Expected Context
- File path string (e.g., `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts`)
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: file path | provides: team determination]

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
