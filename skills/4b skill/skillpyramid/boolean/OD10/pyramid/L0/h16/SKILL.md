---
name: OD-od10-h16
description: |
  The order meets conditions **d (subtotal ≥ CNY 200)**, **e (store-brand item)**, and **f (Saturday)**. These facts are used in **Condition 3** (d ∧ e ∧ f), which maps to the label **\"CNY 20 off\"**. The first true condition is **Condition 3**, overriding earlier conditions.
---

The order meets conditions **d (subtotal ≥ CNY 200)**, **e (store-brand item)**, and **f (Saturday)**. These facts are used in **Condition 3** (d ∧ e ∧ f), which maps to the label **"CNY 20 off"**. The first true condition is **Condition 3**, overriding earlier conditions. 

**Skill:**  
If an order includes a store-brand item, has a subtotal ≥ CNY 200, and is placed on Saturday, the promotion is **"CNY 20 off"**.  

**Unresolved Alternative:**  
The example could also be explained by **Condition 2 (a ∧ b ∧ c)** if "Double points" were the label, but the correct label aligns with **Condition 3**. This confirms the priority of **d ∧ e ∧ f** over earlier conditions.  

**Instance-Specific Guidance:**  
Check **d, e, f** first. If true, apply "CNY 20 off"; otherwise, evaluate earlier conditions.
