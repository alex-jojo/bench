---
name: OD-od10-h17
description: |
  **Provisional Skill for Future Cases:**
---

**Provisional Skill for Future Cases:**

When a customer is a **Member** and places an order via the **App** (facts **b** and **c** are true), but the order **does not include a store-brand item** (fact **e** is false) and was **not placed on a weekend** (fact **f** is false), the promotion is **"No promotion"** (default) because the conditions for **"Double points"** are not met. 

**Observations from H17:**  
- **b** (Member) and **c** (App) are true, but **e** and **f** are false.  
- The submitted label **"Double points"** was incorrect, confirming that **b** and **c** alone are insufficient to trigger this promotion.  

**Unresolved Alternative:**  
It is unclear whether **"Double points"** could be triggered by other combinations of facts (e.g., **a** or **d**). Further data would be needed to confirm if **"Double points"** requires **e** and **f** or another condition.  

**Instance-Specific Guidance:**  
Always verify if **e** (store-brand item) or **f** (weekend order) are true when **b** and **c** are true, as they may override or negate the **"Double points"** promotion.
