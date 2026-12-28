---
name: CO-co09-h06
description: |
  Delegates path-based team assignment to shared capability for generated directory detection
---

# Path-Based Team Assignment for Generated Files

## Purpose
Uses a shared atomic skill to determine team ownership for files containing the 'generated' directory component

## When to Use
- When identifying team ownership for files with 'generated' directory
- For SDK source/test directories with nested directory structures
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v1/generated/codecs/dispatch_codec.py")

## Workflow
[reuse skill: path-based-team-assignment | when: contains "generated" directory | provides: path-based team assignment]
1. The shared skill evaluates the file path against all conditions (a-f)
2. The first matching condition determines the team ownership
3. The result is returned as the team label

## Verification
- Confirm the shared skill correctly identifies "generated" directories
- Validate team assignment matches observed feedback
- Ensure condition priority hierarchy (a > b > c > d > e > f) is maintained

## Constraints / Guardrails
- Reuse reference only applies to files with 'generated' directory
- Shared skill's conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
