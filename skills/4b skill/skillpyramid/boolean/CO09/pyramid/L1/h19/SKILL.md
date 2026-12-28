---
name: CO-co09-h19
description: |
  Determine team ownership for files in 'v2' or 'models' directories using a shared path evaluation skill.
---

# Path-Based Team Assignment for v2/Models Files

## Purpose
A specialized capability to determine team ownership for files in 'v2' or 'models' directories by delegating to a shared path evaluation skill.

## When to Use
- When assigning team ownership for files in 'v2' or 'models' directories
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v2/custom/models/dispatch.py")

## Workflow
1. Split the path by '/' to identify components
2. [reuse skill: path-based-team-assignment | when: file path contains 'v2' or 'models' | provides: team ownership evaluation]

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
