---
name: CO-co12-h02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If a file ends with `.py` (fact **f**) and does **not** contain any directory named `generated`, `v2`, or `models` (facts **c**, **d**, **e**), and is **not** in the `payments` module (fact **a**) or `tests` (fact **b**), it is owned by **@example/sdk-tooling**.  

**Evidence:**  
- Trajectory **H02** confirms that a `.py` file in `sdk/src/orders/v1/...` (no `payments`, `tests`, `generated`, `v2`, or `models`) maps to **@example/sdk-tooling**.  
- The conditions **a**, **b**, **c**, **d**, **e**, **f** are all used exactly once in the logic (e.g., **f** triggers **sdk-tooling** when **c**, **d**, **e** are false and **a**, **b** are false).  

**Unresolved Alternatives:**  
- Files in `payments` (fact **a**) or `tests` (fact **b**) may still require clarification for edge cases (e.g., a `.py` file in `sdk/src/payments/` with no `generated`, `v2`, or `models`).  
- The role of **c**, **d**, **e** in other contexts (e.g., files in `generated/` with `.py` extensions) remains untested.  

**Instance-Specific Guidance:**  
Prioritize **f** (`.py`) and exclude **c**, **d**, **e** (generated/v2/models) to assign to **@example/sdk-tooling** unless **a** (payments) or **b** (tests) applies.
