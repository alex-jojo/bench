---
name: OD-od06-h07
description: |
  **Skill Induction:**
---

**Skill Induction:**  
In the provided example, when the order is placed via the app (**c**) and the merchandise subtotal is at least CNY 200 (**d**), the promotion applied is **"Free shipping"**. This aligns with the first condition being true. However, other conditions (e.g., **f** for Saturday or **e** for store-brand items) may also apply in different scenarios, but they were not triggered in this case.  

**Unresolved Alternatives:**  
- The example does not confirm whether **"Free shipping"** is exclusively tied to **c and d** or if other combinations (e.g., **f and e**) could also trigger it.  
- The default ("No promotion") is only applicable if none of the three conditions are met, but this case was resolved by the first condition.  

**Instance-Specific Guidance:**  
- Prior orders (**a**) and membership status (**b**) are irrelevant here, as they were false in this example.  
- **c (app)** and **d (subtotal ≥200)** are critical for triggering "Free shipping" in this case.  

**Markdown Skill for Future Cases:**  
If the order is placed via the app (**c**) **and** the merchandise subtotal is at least CNY 200 (**d**), apply **"Free shipping"**. Otherwise, evaluate subsequent conditions.
