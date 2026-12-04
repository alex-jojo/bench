---
name: OD-od03-h04
description: |
  **Provisional Skill for Instance H04:**
---

**Provisional Skill for Instance H04:**

- **Observations:**  
  The order meets:  
  - `a` (first order), `c` (app), `d` (subtotal ≥200), `e` (store-brand item), `f` (weekend).  
  - `b` (membership) is **false** (due to "Regular customer").  

- **Inferred Condition Logic:**  
  The submission of **"Double points"** was incorrect, ruling out a condition that would trigger it (likely requiring `a`, `b`, and `c` together). The presence of `e`, `f`, and `d` (store-brand, weekend, subtotal ≥200) suggests the **"CNY 20 off"** promotion applies.  

- **Unresolved Alternatives:**  
  - If `c` (app) and `d` (subtotal ≥200) are part of a **"Free shipping"** condition, it might also apply.  
  - The **default** ("No promotion") is only used if all conditions fail, which is not the case here.  

- **Guidance for Future Cases:**  
  Prioritize conditions involving `e` (store-brand), `f` (weekend), and `d` (subtotal ≥200) for **"CNY 20 off"**. Avoid assuming `b` (membership) is true unless explicitly stated.  

**Cited Trajectory ID:** H04.
