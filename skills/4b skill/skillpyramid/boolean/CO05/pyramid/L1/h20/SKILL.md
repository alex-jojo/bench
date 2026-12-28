---
name: CO-co05-h20
description: |
  Determines team ownership using shared path-based logic from path-based-team-assignment skill
---

# CO-co05-h20: Path-Based Team Assignment

## Purpose
Applies shared path-based team assignment logic to determine ownership for SDK source files

## When to Use
- When evaluating team ownership for SDK source files
- When path structure follows standard directory patterns
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v1/custom/codecs/dispatch_codec.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: file path structure | provides: team assignment logic]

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
