---
name: CO-co09-h02
description: |
  **Provisional Skill for File Ownership Assignment**
---

**Provisional Skill for File Ownership Assignment**  
- **If the path starts with `sdk/tests/`**, assign to `@example/core` (as in H02).  
- **Else if the path is under `sdk/src/payments/` or `sdk/tests/payments/` and ends with `.py`**, assign to `@example/payments`.  
- **Else if any directory component is `generated`, `v2`, or `models`**, assign to `@example/sdk-tooling`.  
- **Default to `@example/quality`**.  

**Evidence**:  
- H02 confirms `sdk/tests/...` maps to `@example/core` (even with `payments` in the path).  
- Unresolved: Whether `@example/payments` applies to `sdk/tests/payments/...` files ending in `.py` (not tested in H02).
