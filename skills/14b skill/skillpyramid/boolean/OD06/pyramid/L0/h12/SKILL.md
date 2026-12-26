---
name: OD-od06-h12
description: |
  **Skill:**
---

**Skill:**  
When the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item, apply **"Free shipping"**.  

**Observations:**  
- Trajectory H12 confirms that `d` (subtotal ≥ CNY 200) and `e` (store-brand item) together trigger "Free shipping".  
- Other facts (`a`, `b`, `c`, `f`) are not required for this condition.  

**Unresolved Alternatives:**  
- It is unclear whether `d` or `e` alone could also trigger "Free shipping" in other cases (not ruled out by this example).  
- The mapping of other facts to conditions (e.g., `a` + `b` for "Double points" or `c` + `f` for "CNY 20 off") remains untested.  

**Future Guidance:**  
Prioritize checking `d` and `e` for "Free shipping". If both are true, apply it immediately. Otherwise, evaluate other conditions.
