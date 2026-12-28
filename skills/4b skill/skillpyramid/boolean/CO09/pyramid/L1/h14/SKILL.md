---
name: CO-co09-h14
description: |
  Team assignment logic delegating to reusable path-based team determination
---

# CO-co09-h14: Team Assignment by File Path

## Purpose
A higher-level skill that delegates path-based team assignment to a reusable component, ensuring consistent ownership determination across test files.

## When to Use
- When assigning team ownership for test files in SDK directories
- For file paths starting with "sdk/tests/"
- When evaluating directory components like generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/orders/v1/generated/models/dispatch.test.ts")

## Workflow
1. Split the path by '/' to identify components
2. [reuse skill: path-based-team-assignment | when: path starts with sdk/tests/ | provides: team assignment]
3. Apply the first matching condition from the hierarchy
4. Use default @example/core if no conditions are met

## Verification
- Test paths against all condition combinations
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
