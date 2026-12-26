---
name: OD-od12-h18
description: |
  **Provisional Skill for Instance H18:**
---

**Provisional Skill for Instance H18:**

- **Observations:**  
  The order was placed via the app (`c = true`) and the merchandise subtotal was ≥ CNY 200 (`d = true`). These two facts triggered the "CNY 20 off" promotion.  

- **Confirmed Rule:**  
  If `c AND d` are true, apply **"CNY 20 off"**.  

- **Unresolved Alternatives:**  
  Other combinations (e.g., `f AND e`, or `a AND b`) are untested in this case but remain plausible for other scenarios.  

- **Evidence Rules Out:**  
  Conditions relying on `b` (membership = "Member") or `e` (store-brand item) are excluded here, as both were false.  

**Future Guidance:**  
Prioritize checking `c AND d` first for "CNY 20 off". If false, evaluate other conditions in order.
