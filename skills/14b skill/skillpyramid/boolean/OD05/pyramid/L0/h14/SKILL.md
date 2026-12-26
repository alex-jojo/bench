---
name: OD-od05-h14
description: |
  **Skill for Instance H14:**
---

**Skill for Instance H14:**

- **Observations:**  
  - The order qualifies for **fact d** (subtotal ≥ CNY 200) and **fact e** (includes store-brand item).  
  - The customer is a **Member** (**fact b**), but the order was placed via **Website** (**fact c** is false).  
  - The order was placed on **Wednesday** (**fact f** is false).  

- **Condition Analysis:**  
  - The submitted label **"Double points"** is incorrect. This suggests that **Condition 1** (likely involving **a** and **b**) does not apply here.  
  - **Condition 2** (e.g., **d** and **e**) might trigger **"Free shipping"** (as subtotal ≥ 200 and store-brand item present).  
  - **Condition 3** (e.g., **b** and **c**) is invalid because **c** is false.  

- **Unresolved Alternatives:**  
  - The **default** promotion ("No promotion") is only used if all three conditions are false.  
  - **"CNY 20 off"** could apply if **d** and **f** are true (but **f** is false here).  

- **Instance-Specific Guidance:**  
  Prioritize **"Free shipping"** if **d** and **e** are true, unless another condition overrides it. Avoid assuming **"Double points"** applies without **c** (app channel).  

**Supporting Trajectory ID:** H14.
