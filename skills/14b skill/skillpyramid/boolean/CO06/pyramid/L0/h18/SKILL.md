---
name: CO-co06-h18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If a file path contains **`generated`**, **`v2`**, and **`models`** directories at any depth, assign **`@example/core`**. This is supported by trajectory **H18**, where `sdk/src/orders/v2/generated/models/dispatch.ts` triggered this rule.  

**Unresolved Alternatives:**  
- Files with `.py` extensions (condition f) might map to `@example/sdk-tooling`, but this case does not apply here.  
- The default `@example/quality` remains untested unless no conditions match.  

**Instance-Specific Guidance:**  
Prioritize the presence of `generated`, `v2`, and `models` directories (in any order or depth) over other conditions. Only if these are absent, evaluate `a`/`b` (payments-related paths) or `f` (`.py` files).
