---
name: OD-od10-h04
description: |
  **Provisional Skill for Instance H04**
---

**Provisional Skill for Instance H04**  
- **Observations**:  
  - The order is the customer's first (a = true).  
  - The customer is a "Regular customer" (b = false).  
  - The order was placed via the app (c = true).  
  - The subtotal is below CNY 200 (d = false).  
  - The order includes a store-brand item (e = true).  
  - The order was placed on a weekday (f = false).  

- **Inferred Condition Logic**:  
  The first true condition likely evaluates **a (first order)**, which maps to **"Double points"**. The submitted label **"CNY 20 off"** was incorrect because it corresponds to a later condition (e.g., c or e) that was not the first to trigger.  

- **Unresolved Alternatives**:  
  - The exact mapping of conditions to promotions (e.g., whether "Double points" is tied to a single fact or a combination) remains ambiguous.  
  - The role of **e (store-brand item)** and **c (app)** in other conditions is untested but could influence secondary promotions.  

- **Instance-Specific Guidance**:  
  Prioritize **a (first order)** as the primary trigger for **"Double points"**. Avoid assuming "CNY 20 off" applies unless **d (subtotal ≥ CNY 200)** or **b (Member)** is true.  

**Cited Trajectory**: H04 (incorrect submission of "CNY 20 off" despite a = true).
