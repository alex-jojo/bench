---
name: CO-co08-h10
description: |
  Determines team ownership by delegating to directory-structure-analysis for path evaluation
---

# CO-co08-h10

## Purpose
Identifies team ownership for paths matching payments directory structure using shared analysis

## When to Use
When evaluating file paths that may match payments directory structure rules

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: path starts with sdk/tests/ | provides: directory structure analysis]
[reuse skill: directory-structure-analysis | when: path contains payments directory | provides: payments team assignment]

## Verification
- Test paths like sdk/tests/payments/... → @example/payments
- Test sdk/src/payments/... → @example/payments
- Test sdk/src/orders/v2/... → @example/core
- Test sdk/src/orders/generated/... → @example/sdk-tooling

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- Filename checks (f) only apply if no earlier conditions are met
- payments directory must be immediately after sdk/src/ or sdk/tests/

## Output
Team assignment based on path structure:
- @example/payments
- @example/quality
- @example/sdk-tooling
- @example/core
