---
name: CO-co07-h06
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` (condition **b**) and contains a directory component of `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), assign `@example/sdk-tooling`.  

**Observations from trajectory H06:**  
- Path starts with `sdk/tests/` (condition **b** is true).  
- Contains `generated` and `v2` (conditions **c** and **d** are true).  
- The submitted label `@example/payments` was incorrect, confirming that **b** alone is insufficient to assign **payments**.  

**Unresolved alternatives:**  
- The exact mapping of conditions to labels is not fully specified, but **b** combined with **c/d/e** likely maps to **sdk-tooling**.  
- Other conditions (e.g., **a**, **f**) may override this in different contexts.  

**Future guidance:**  
Prioritize `@example/sdk-tooling` for paths under `sdk/tests/` with `generated`, `v2`, or `models`. Use `@example/payments` only when the directory after `sdk/src/` or `sdk/tests/` is **exactly** `payments` (condition **a**).
