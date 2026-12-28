---
name: CO-co10-h18
description: |
  The file path `sdk/src/orders/v1/generated/models/dispatch.ts` meets **condition c** (a directory component is exactly `generated`). According to the rules, this maps to the team `@example/core`.
---

The file path `sdk/src/orders/v1/generated/models/dispatch.ts` meets **condition c** (a directory component is exactly `generated`). According to the rules, this maps to the team `@example/core`. 

**Skill:**  
If a file path contains the directory `generated`, the team is `@example/core`.  
**Unresolved alternative:**  
If the path includes `v2` or `models` (conditions d or e), the team might be `@example/sdk-tooling` or `@example/core`, but the presence of `generated` definitively assigns it to `@example/core`.  
**Instance-specific guidance:**  
Check for `generated` in the directory hierarchy to assign `@example/core`.
