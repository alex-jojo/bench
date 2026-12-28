---
name: CO-co05-h05
description: |
  Delegates team assignment logic to the shared path-based-team-assignment skill for consistent file path analysis
---

# CO-co05-h05: File Path Team Assignment

## Purpose
Delegates file path analysis to a shared capability for consistent team assignment based on directory structure

## When to Use
- When determining team ownership for file paths in SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path structure | provides: team assignment logic]

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions (e.g., .test.ts) are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
