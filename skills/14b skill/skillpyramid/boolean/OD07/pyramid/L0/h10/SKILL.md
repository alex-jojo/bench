---
name: OD-od07-h10
description: |
  **Skill for Instance H10:**
---

**Skill for Instance H10:**

- **Observations:**  
  - The order was placed on **Saturday** (fact **f** is true).  
  - The **merchandise subtotal** is **CNY 86** (fact **d** is false).  
  - The customer is a **Member** (fact **b** is true) but used the **Website** (fact **c** is false).  
  - No **store-brand items** (fact **e** is false).  

- **Condition Analysis:**  
  - **Condition 1** (e.g., `a AND e`): Fails because **e** is false.  
  - **Condition 2** (e.g., `b AND c AND d`): Fails because **c** and **d** are false.  
  - **Condition 3** (e.g., `f AND d`): Fails because **d** is false.  
  - **Default:** "No promotion" applies when all conditions fail.  

- **Conclusion:**  
  The submission of "Free shipping" was incorrect because the subtotal (**d**) did not meet the threshold. The correct promotion is **"No promotion"**.  

**Instance-Specific Guidance:**  
- When **f** is true (weekend order) but **d** is false (subtotal < CNY 200), and no other conditions apply, the default is **"No promotion"**.  
- **Unresolved Alternatives:** Other conditions (e.g., involving **b** or **a**) may apply in different scenarios but are not triggered here.
