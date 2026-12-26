---
name: CO-co08-h16
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation**:  
If a file path starts with `sdk/tests/` and contains a directory named `models` at any depth, it is owned by `@example/sdk-tooling`. Other test files (without `models`) are owned by `@example/quality`.  

**Supporting Trajectory**:  
- **H16**: Path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` contains `models`, so correct label is `@example/sdk-tooling` (not `@example/quality` as submitted).  

**Unresolved Alternatives**:  
- The presence of `generated`, `v2`, or `.py` files might affect the mapping, but these cases are untested here.  
- Files in `sdk/src/` or `sdk/tests/payments/` (matching condition `a`) are explicitly owned by `@example/payments`.  

**Instance-Specific Guidance**:  
- Prioritize `models` in the path for `@example/sdk-tooling`.  
- Default to `@example/quality` for test files without `models`.  
- Always check for `payments` in `sdk/src/` or `sdk/tests/` first.
