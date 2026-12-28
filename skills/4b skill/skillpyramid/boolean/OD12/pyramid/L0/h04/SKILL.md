---
name: OD-od12-h04
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The example shows that when the merchandise subtotal is at least CNY 200 (condition **d**), the promotion is **"CNY 20 off"**. However, this only applies if **d** is evaluated before other conditions (like **a** or **b**). The customer's first-order status (**a**) and membership (**b**) are not the first conditions checked here, as the promotion was triggered by **d**. This suggests that **d** is prioritized over **a** and **b** in this instance.  

**Untested Possibility:**  
If the three conditions were ordered differently (e.g., **a** first), the promotion might have been **"Double points"**. However, the example confirms that **d** was the first true condition.  

**Instance-Specific Guidance:**  
- **d** (merchandise subtotal ≥ CNY 200) directly triggers **"CNY 20 off"** in this case.  
- **a** (first order) and **b** (membership) are not the first conditions checked here, so their promotions (e.g., **"Double points"**) are not applicable.  
- **e** (store-brand item) and **f** (Saturday/Sunday) are false, so they do not influence the result.  

**Unresolved Alternative:**  
The order channel (**c**) is "Website," which is not the app, but the promotion was still applied based on **d**. This implies that **c** is not a condition in this instance’s three conditions.  

**Markdown Skill:**  
If the merchandise subtotal is at least CNY 200 (**d**), apply **"CNY 20 off"**. If **d** is false, check other conditions in order; otherwise, default to **"No promotion"**.
