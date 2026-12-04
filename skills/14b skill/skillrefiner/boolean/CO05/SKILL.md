---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository using strict evaluation order.

## Routing Procedure
Evaluate conditions in this explicit priority order:
1. If (c AND d AND f) → @example/core
2. If (b) → @example/quality (test files are exclusively quality-owned)
3. If (d OR e) AND f → @example/sdk-tooling
4. If a → @example/payments
5. Default → @example/core

## Repository Evidence
- Test files in `sdk/tests/` are quality-owned regardless of nested directories
- Generated/v2/models directories with .py files indicate tooling/core
- Payments module detection only applies to `sdk/src/payments/` and `sdk/tests/payments/`

## References
Consult this rule set for all path evaluations.
