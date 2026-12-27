---
name: CO-co08-h08
description: |
  Analyzes file paths to determine team ownership using the directory-structure-analysis skill for prioritized condition evaluation.
---

# CO-co08-h08: File Path Team Assignment

## Purpose
Delegates directory structure analysis to a reusable component to determine team ownership based on path conditions.

## When to Use
When evaluating file paths for team assignment using prioritized directory and filename conditions.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: analyzing file path | provides: team assignment based on path structure]
1. The directory-structure-analysis skill evaluates the path against conditions a-f in order.
2. Returns the first matching condition's team assignment (e.g., @example/core for "v2" directories).

## Verification
- Test paths like `sdk/src/payments/...` → @example/payments
- Test `sdk/src/orders/v2/...` → @example/core
- Test `sdk/src/orders/generated/...` → @example/sdk-tooling

## Constraints / Guardrails
- Reuse reference strictly follows the prioritized condition order (a > b > c > d > e > f)
- Directory checks (c, d, e) occur before filename check (f)
- "payments" directory must be immediately after `sdk/src/` or `sdk/tests/`

## Output
Team assignment based on path structure:
- @example/payments
- @example/quality
- @example/sdk-tooling
- @example/core
