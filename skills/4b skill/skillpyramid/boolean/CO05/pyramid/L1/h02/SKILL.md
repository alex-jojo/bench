---
name: CO-co05-h02
description: |
  Determines team ownership for SDK source files using path-based logic with reuse of path-based-team-assignment skill
---

# CO-co05-h02: Path-Based Team Assignment for SDK Source Files

## Purpose
Assigns file paths to teams based on directory structure and filename rules using a shared path analysis capability

## When to Use
- When determining team ownership for SDK source files under sdk/src/
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v1/custom/codecs/dispatch_codec.ts")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: file path under sdk/src/ | provides: path-based team assignment logic]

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
