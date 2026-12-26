---
name: CO-co02-h12
description: |
  Skill:
---

### Skill:  
If a file path contains the directory `v2` at any depth, it is assigned to `@example/payments`.  

**Supporting Trajectory**:  
- **H12**: Path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` contains `v2` → labeled `@example/payments` (correct).  

**Unresolved Alternatives**:  
- The rule may conflict with other conditions (e.g., `sdk/src/payments/...` for `@example/payments`).  
- No evidence yet confirms whether `v2` alone overrides other directory structures.  

**Instance-Specific Guidance**:  
Prioritize `v2` presence in the path for `@example/payments` unless a stricter condition (e.g., immediate `payments` directory) applies.
