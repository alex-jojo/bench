---
name: CO-co01-h02
description: |
  Provisional Skill for Path-Based Team Assignment
---

### Provisional Skill for Path-Based Team Assignment

**Observation from H02:**  
The path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` includes directory components `generated` and `v2`, which satisfy **c** and **d**. Despite being in `sdk/src/payments/...`, the correct label was **@example/core**, not **@example/payments**. This implies that **c, d, or e** (generated, v2, models) override other conditions.

**Rule Derived:**  
If a path contains **generated**, **v2**, or **models** at any depth (regardless of parent directories), the team is **@example/core**. This takes precedence over:  
- `sdk/tests/...` (→ @example/quality)  
- `.py` filenames (→ @example/payments)  
- Default: **@example/sdk-tooling**  

**Unresolved Alternatives:**  
- Could `sdk/src/payments/...` paths without `generated`, `v2`, or `models` still be owned by **@example/payments**? (Not yet confirmed.)  
- Are **c, d, e** always decisive, or could exceptions exist? (No evidence yet.)  

**Instance-Specific Guidance:**  
Prioritize **c, d, e** (generated, v2, models) first. If none are present, check:  
1. `sdk/tests/...` → @example/quality  
2. `.py` → @example/payments  
3. Default → @example/sdk-tooling  

**Supporting Trajectory ID:** H02
