---
name: CO-co09-h03
description: |
  Assigns team ownership based on file path structure using a shared path evaluation capability
---

# Team Assignment for Test Files

## Purpose
Determine team ownership for test files using a shared path evaluation capability

## When to Use
- When assigning teams to test files in SDK directories
- For file paths starting with "sdk/tests/"
- When evaluating directory structure for team assignment

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts")

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with "sdk/tests/" | provides: team ownership]

## Verification
- Confirm team assignment matches observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)
- Test paths with and without directory overrides

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
