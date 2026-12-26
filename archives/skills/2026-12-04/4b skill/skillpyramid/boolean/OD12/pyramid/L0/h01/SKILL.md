---
name: OD-od12-h01
description: |
  **Skill:**
---

**Skill:**  
The promotion is determined by the first true condition among three specific rules. If the customer has a first order (a) and is a member (b), the promotion is **"Double points"**. If the order is placed via the app (c) and the subtotal is ≥CNY 200 (d), the promotion is **"Free shipping"**. If the order includes a store-brand item (e) or is placed on weekends (f), the promotion is **"CNY 20 off"**. If none apply, the default is **"No promotion"**.  

**Analysis for this case:**  
- **a (first order):** True (prior_completed_orders = 0).  
- **b (member):** True (membership_status = "Member").  
- **c (app):** True (order_channel = "App").  
- **d (subtotal ≥200):** True (218 CNY).  
- **e (store-brand item):** False (product_brands = "Third-party brands only").  
- **f (weekend):** False (order_day = "Wednesday").  

**Conditions evaluated:**  
1. **a AND b (first order + member):** True → **"Double points"**.  
2. **c AND d (app + subtotal ≥200):** True → **"Free shipping"** (but this is not the first true condition).  
3. **e OR f (store-brand + weekend):** False.  

**Feedback:**  
The submitted label **"Free shipping"** was incorrect. The correct promotion is **"Double points"** because the first true condition (a AND b) applies.  

**Unresolved Alternative:**  
If the first condition were **d (subtotal ≥200)**, the promotion would be "Free shipping". However, since **a AND b** is true and checked first, "Double points" is the correct label.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **a (first order)** and **b (member)** first. If these are true, "Double points" is the promotion. Subsequent conditions (e.g., d for subtotal) only apply if earlier conditions are false.
