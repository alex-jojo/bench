---
name: CO-co11-h15
description: |
  Determines the correct team for file paths using a reusable path evaluation skill.
---

# Determine Team for File Paths

## Purpose
Delegates team assignment to a reusable path evaluation skill based on file path structure.

## When to Use
- When needing to determine team ownership for file paths
- When implementing path-based team assignment logic
- When reusing standardized path evaluation capabilities

## Inputs / Expected Context
- File path string
- Ordered evaluation rules (a, b, c, d, e)
- Allowed team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
[reuse skill: determine-team-by-path-conditions | when: evaluating file path | provides: team assignment based on path conditions]
1. The skill evaluates the file path against the ordered conditions (a → b → c → d → e)
2. Returns the correct team label based on the first true condition
3. Ensures conditions are checked in the specified order

## Verification
- Confirm team assignment matches the first true condition in the ordered evaluation
- Validate that conditions are checked in the specified order (a → b → c → d → e)
- Ensure the team label is one of the allowed options

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e)
- The team label must be one of the allowed options
- The path must be a valid string path
- The evaluation must be deterministic based on the path structure

## Output
The correct team label for the file path based on the first true condition in the ordered evaluation rules.
