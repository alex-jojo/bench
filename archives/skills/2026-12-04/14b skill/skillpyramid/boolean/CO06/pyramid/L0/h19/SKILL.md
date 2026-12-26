---
name: CO-co06-h19
description: |
  **Skill for Future Cases in This Instance**
---

**Skill for Future Cases in This Instance**

- **Observation**: The path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` was correctly labeled `@example/core`.  
- **Key Facts**:  
  - The path starts with `sdk/tests/` (fact **b**).  
  - The path contains a `generated` directory component (fact **c**).  
- **Inference**: When a path starts with `sdk/tests/` **and** includes the `generated` directory (at any depth), assign to `@example/core`.  
- **Unresolved Alternatives**:  
  - Could `generated` alone (without `sdk/tests/`) map to a different team (e.g., `@example/sdk-tooling`)?  
  - Could `sdk/tests/` paths without `generated` map to `@example/quality`?  
- **Supported by**: Trajectory ID **H19**.  

**Guidance**: Prioritize `generated` in `sdk/tests/` paths for `@example/core`. Test other combinations (e.g., `v2`, `models`) to refine rules.
