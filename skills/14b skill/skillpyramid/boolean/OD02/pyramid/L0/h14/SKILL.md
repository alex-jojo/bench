---
name: OD-od02-h14
description: |
  **Provisional Skill for Instance H14:**
---

**Provisional Skill for Instance H14:**

- **Observations:**  
  - The order includes a store-brand item (**e = true**) and has a merchandise subtotal ≥ CNY 200 (**d = true**).  
  - The order was placed on Saturday (**f = true**), but the order channel was "Website" (**c = false**) and membership status is "Regular customer" (**b = false**).  

- **Condition Mapping:**  
  - The correct label **"Double points"** was applied. This aligns with a condition requiring **d AND e** (subtotal ≥ 200 **and** store-brand item).  
  - Other conditions (e.g., **f AND c** for "CNY 20 off" or **b** for "Free shipping") are **not met** due to **c = false** and **b = false**.  

- **Unresolved Alternatives:**  
  - The exact structure of the three ordered conditions is not fully confirmed, but **d AND e** is strongly supported by this case.  
  - Alternative explanations (e.g., **e OR f** triggering "Double points") are not ruled out but lack evidence here.  

**Guidance for Future Cases:**  
If an order includes a store-brand item (**e**) and has a subtotal ≥ CNY 200 (**d**), apply **"Double points"**. Verify other conditions only if **d AND e** are false.  

**Cited Trajectory:** H14.
