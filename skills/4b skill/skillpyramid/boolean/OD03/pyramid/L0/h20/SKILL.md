---
name: OD-od03-h20
description: |
  The customer's order meets the following facts:
---

The customer's order meets the following facts:  
- **d** (merchandise subtotal ≥ CNY 200, 218 CNY)  
- **e** (includes a store-brand item)  
- **f** (placed on Saturday).  

The three conditions are evaluated in order. The first true condition determines the promotion. Since **e** (store-brand item) is true, and **d** and **f** are also true, the promotion is determined by the first applicable condition.  

**Key deduction**:  
- If the first condition is **e (store-brand item)**, the promotion is **"Double points"**.  
- The submission of **"Free shipping"** was incorrect, indicating that the first condition does not trigger this promotion.  

**Unresolved alternatives**:  
- The first condition could be **d (subtotal ≥200)**, which might trigger "Free shipping" or "CNY 20 off".  
- However, the correct promotion is **"Double points"** because **e** is true and takes precedence.  

**Skill**:  
If the order includes a store-brand item (**e**), the promotion is **"Double points"**. The subtotal and day of the week (**d**, **f**) are secondary unless **e** is false.  

**Instance-specific guidance**:  
- Prior orders (**a**) and membership status (**b**) are irrelevant here.  
- The order channel (**c**) is irrelevant.  
- The correct promotion is **"Double points"** when **e** is true.
