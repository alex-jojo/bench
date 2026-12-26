---
name: OD-od10-h11
description: |
  The correct promotion for the given order is **\"CNY 20 off\"**.
---

The correct promotion for the given order is **"CNY 20 off"**. 

**Analysis:**  
The order meets the following conditions:  
- **d (merchandise subtotal ≥ CNY 200)**: True (218 CNY).  
- **e (includes a store-brand item)**: True.  
- **f (order placed on weekend)**: False (Wednesday).  

Since the three conditions are evaluated in order, the first true condition is **d**, which triggers the **"CNY 20 off"** promotion. The submission of **"Double points"** was incorrect, confirming that the first condition (a) was not applicable here.  

**Skill:**  
If the merchandise subtotal is ≥ CNY 200 and the order includes a store-brand item, the promotion is **"CNY 20 off"**. Unresolved alternatives include scenarios where the first true condition is not d (e.g., if the order day were a weekend).  

**Instance-specific guidance:**  
- Check the subtotal and store-brand item presence for "CNY 20 off".  
- If the order day is a weekend, prioritize that condition over others.
