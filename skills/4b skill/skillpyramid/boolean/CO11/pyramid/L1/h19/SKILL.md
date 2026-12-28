---
name: CO-co11-h19
description: |
  Determines the correct team for a file path by delegating to a reusable path evaluation skill.
---

# CO-co11-h19

## Purpose
Determine the correct team for a file path by evaluating it against predefined conditions using a reusable skill.

## When to Use
- When needing to determine team ownership based on file path structure
- When implementing path-based team assignment logic
- When delegating team determination to a reusable capability

## Inputs / Expected Context
- File path string (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`)
- Reusable path evaluation skill (`determine-team-by-path-conditions`)

## Workflow
1. [reuse skill: determine-team-by-path-conditions | when: file path | provides: team determination]
2. The skill evaluates the path against conditions a-e in order:
   - a: path starts with `sdk/src/payments/` → `@example/payments`
   - b: path starts with `sdk/tests/` → `@example/payments`
   - c: directory contains `generated` → `@example/sdk-tooling`
   - d: directory contains `v2` → `@example/core`
   - e: directory contains `models` → `@example/core`
3. Returns the correct team label based on the first true condition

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
