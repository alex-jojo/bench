---
name: CO-co05-h18
description: |
  Determines team ownership for file paths using a reusable path-based logic skill
---

# CO-co05-h18: File Path Team Assignment

## Purpose
Leverages a shared path-based logic skill to determine team ownership for file paths

## When to Use
- When assigning teams based on file path structure
- When path contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v2/generated/codecs/dispatch_codec.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: "sdk/src/orders/v2/generated/codecs/dispatch_codec.py" | provides: "team assignment based on path structure"]

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions (e.g., .py) are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
