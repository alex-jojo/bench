---
name: OD-od07-h18
description: |
  **Skill for Instance H18**
---

**Skill for Instance H18**  
If the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item, apply **"Free shipping"**.  

**Observations:**  
- Trajectory H18 confirms this rule: `d` (subtotal ≥200) and `e` (store-brand item) are true, triggering "Free shipping."  
- Other facts (`a`, `c`, `f`) are false here, so they do not interfere.  

**Unresolved Alternatives:**  
- It is unclear whether `d` and `e` alone are sufficient for "Free shipping" or if additional conditions (e.g., `b` for members) might also apply. This requires further data to confirm.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `d` and `e` for "Free shipping" unless contradicted by other rules.
