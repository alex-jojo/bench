---
name: team-ownership-rules
description: |
  Determines team ownership based on file paths using priority conditions and default rules.
---

# Team Ownership Rules

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## When to Use
- When determining team ownership for SDK files
- For paths that don't meet any explicit conditions

## Inputs / Expected Context
- File path string
- Team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core

## Workflow
1. **Check condition a**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
2. **Check condition b**: If path starts with `sdk/tests/` → assign to @example/quality
3. **Check condition c**: If path contains `generated`, `v2`, or `models` at any depth → assign to @example/sdk-tooling
4. **Default**: If none of the above → assign to @example/core

## Verification
- Confirm path matches condition a, b, c, or default
- Validate team assignment aligns with priority order

## Constraints / Guardrails
- Conditions are evaluated in strict priority order (a > b > c)
- Default applies only if all conditions are false
- Filename extensions (e.g., .py) are not part of the conditions

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
