---
name: CO-co09-h13
description: |
  Skill Induction: Delegates path-based team assignment to reusable infrastructure
---

# CO-co09-h13: Path-Based Team Assignment Delegate

## Purpose
A concrete implementation that delegates team assignment logic to the path-based-team-assignment skill, ensuring consistent team ownership determination across similar file paths.

## When to Use
- When assigning team ownership based on file path structure
- For file paths in SDK source/test directories
- When evaluating directory components like payments, tests, generated, v2, models

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v1/generated/models/refund.py")

## Workflow
1. Split the path by '/' to identify components
2. [reuse skill: path-based-team-assignment | when: path is processed | provides: team assignment]
3. The team is determined by the output of the reused skill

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
