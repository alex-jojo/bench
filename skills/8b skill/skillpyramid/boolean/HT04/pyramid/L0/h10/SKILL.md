---
name: HT-ht04-h10
description: |
  **Skill:** When conditions **a**, **b**, and **c** are all false, the default hotel **Qinglan Hotel** is selected.
---

**Skill:** When conditions **a**, **b**, and **c** are all false, the default hotel **Qinglan Hotel** is selected.  

**Observations:**  
- The trip involves a **flight** (so **b = false**), a **single night** (so **c = false**), and a **meeting at 14:00** (so **a = false**).  
- **e** (first visit) and **f** (multiple travelers) are true but not part of the evaluated conditions.  
- Since all three conditions are false, the default is applied.  

**Unresolved Alternative:** If the default mapping includes other factors (e.g., **e** or **f**), the correct hotel might differ. However, the feedback rules out **Yunbo Hotel**, confirming the default is not that option.  

**Instance-Specific Guidance:** Prioritize the default option when **a**, **b**, and **c** are false. Avoid **Yunbo Hotel** in this scenario.
