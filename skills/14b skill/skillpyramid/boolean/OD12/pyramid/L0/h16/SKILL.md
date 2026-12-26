---
name: OD-od12-h16
description: |
  **Skill for Instance H16:**
---

**Skill for Instance H16:**

- **Observations:**  
  - `b` (Membership: "Member") is **true**.  
  - `d` (Subtotal ≥ CNY 200) is **true**.  
  - `f` (Order on Saturday/Sunday) is **true**.  

- **Provisional Rule:**  
  If **`b` AND `d`** (Member + Subtotal ≥ CNY 200), apply **"CNY 20 off"**.  

- **Unresolved Alternatives:**  
  - The role of `f` (weekend) and other facts (e.g., `c`, `e`) in other conditions remains untested.  
  - No evidence yet confirms whether `f` alone or in combination with other facts triggers a different promotion.  

- **Supporting Trajectory:**  
  - Confirmed by **H16** (correct submission: "CNY 20 off" when `b` and `d` were true).  

**Future Guidance:**  
Prioritize checking **`b` AND `d`** first for "CNY 20 off". If false, evaluate other conditions involving `f` or other facts.
