---
name: CO-co12-h13
description: |
  Skill:
---

### Skill:  
If the path contains a directory component `v2` (condition **d**), the file is **not** owned by `@example/payments`. Instead, it likely belongs to `@example/sdk-tooling` or another team based on the ordered conditions.  

**Evidence**:  
- In **H13**, the path `sdk/src/orders/v2/...` contains `v2`, satisfying **d**. The submitted label `@example/payments` was incorrect, ruling out payments for this case.  
- Condition **a** (directory after `sdk/src/` is `payments`) is false here (it’s `orders`).  
- Condition **b** (starts with `sdk/tests/`) is also false.  

**Unresolved Alternatives**:  
- The exact mapping between conditions and labels (e.g., **d** → `@example/sdk-tooling`) is not explicitly confirmed by this example alone.  
- Other paths with `v2` might map to different teams depending on other conditions.  

**Instance-Specific Guidance**:  
For paths with `v2` in any directory, prioritize **d** over **a** or **b**, and avoid labeling as `@example/payments` unless **a** is explicitly satisfied.
