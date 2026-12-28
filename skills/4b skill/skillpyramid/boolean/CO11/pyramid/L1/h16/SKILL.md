---
name: CO-co11-h16
description: |
  Determines the correct team for a file path by delegating to a reusable path evaluation skill.
---

# Determine Team for Test Files

## Purpose
Identifies the correct team for test files based on path conditions using a reusable evaluation skill.

## When to Use
- When assigning teams to test files
- When implementing path-based team determination for test artifacts
- When needing to delegate team determination to a standardized capability

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts`)
- Reusable path evaluation skill (`determine-team-by-path-conditions`)

## Workflow
[reuse skill: determine-team-by-path-conditions | when: file path starts with `sdk/tests/` | provides: team assignment based on path conditions]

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
