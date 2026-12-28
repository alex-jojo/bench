---
name: CO-co02-h07
description: |
  The correct team for the file path `sdk/src/payments/v1/generated/models/refund.ts` is determined by the first applicable condition.
---

The correct team for the file path `sdk/src/payments/v1/generated/models/refund.ts` is determined by the first applicable condition. 

**Condition a** is satisfied because the path starts with `sdk/src/payments/`, making the module `payments`. This takes precedence over other conditions (e.g., `generated`, `v2`, or `models` directories). The submitted label `@example/sdk-tooling` is incorrect, and the correct team is `@example/payments`.

**Skill Induction**:  
The path's directory structure under `sdk/src/payments/` (even with nested directories like `v1`, `generated`, or `models`) unambiguously maps to `@example/payments`. However, if the path were in `sdk/tests/payments/` or contained `generated`/`v2`/`models` at higher levels, the team would differ. The evidence rules out `@example/sdk-tooling` here, but `@example/quality` or `@example/core` remain untested possibilities. 

**Instance-Specific Guidance**:  
Always prioritize condition a when the path starts with `sdk/src/payments/`. Nested directories like `generated` or `models` do not override this unless condition a is invalid (e.g., `sdk/tests/payments/`).
