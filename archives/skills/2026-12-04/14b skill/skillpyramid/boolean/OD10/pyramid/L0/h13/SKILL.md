---
name: OD-od10-h13
description: |
  **Skill:**
---

**Skill:**  
When evaluating promotions, prioritize the first condition that matches the order facts. In this case, the order qualifies for **"CNY 20 off"** because it meets **a (first order)** and **d (subtotal ≥ CNY 200)**, which likely triggers the first condition. The submitted **"Free shipping"** was incorrect because the first applicable condition (CNY 20 off) overrides subsequent ones.  

**Observations from H13:**  
- **a (true)**, **c (true)**, **d (true)**, **b (false)**, **e (false)**, **f (false)**.  
- The order’s **first condition** (likely involving **a AND d**) is satisfied, making **"CNY 20 off"** the correct promotion.  
- **"Free shipping"** was incorrectly selected, ruling out any condition relying on **c AND d** as the first applicable rule.  

**Unresolved alternatives:**  
- The exact structure of the three conditions is unclear, but **a AND d** likely precedes **c AND d** in evaluation order.  
- The default ("No promotion") is not triggered here, as the first condition applies.  

**Future guidance:**  
Check for **a AND d** first. If true, apply **"CNY 20 off"**. Only proceed to subsequent conditions if the first is false.
