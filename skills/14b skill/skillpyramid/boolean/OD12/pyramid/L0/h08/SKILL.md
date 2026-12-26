---
name: OD-od12-h08
description: |
  **Skill for Instance H08**
---

**Skill for Instance H08**  
- **Observations**:  
  - The order is the customer's first (a = true), subtotal ≥ CNY 200 (d = true), and includes a store-brand item (e = true).  
  - The customer is a "Member" (b = true), but the order was placed via the **Website** (c = false), and on **Saturday** (f = true).  

- **Condition Evaluation**:  
  - **Condition 1**: `a AND d` → **True** (first order + subtotal ≥ 200). This triggers **"CNY 20 off"**.  
  - **Condition 2** and **Condition 3** are irrelevant since Condition 1 is true.  

- **Error in Submission**:  
  - The submitted label **"Free shipping"** was incorrect because **Condition 1** (a AND d) takes precedence.  

- **Unresolved Alternatives**:  
  - No evidence rules out other condition mappings (e.g., `b AND e` for "Double points"), but **Condition 1** is the first applicable rule.  

**Guidance for Future Cases**:  
Prioritize checking `a AND d` (first order + subtotal ≥ 200) first, as it directly triggers **"CNY 20 off"**. Avoid assuming "Free shipping" unless `c OR f` is the first true condition.  

**Supporting Trajectory ID**: H08.
