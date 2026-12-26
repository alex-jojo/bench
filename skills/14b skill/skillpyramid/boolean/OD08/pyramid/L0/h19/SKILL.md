---
name: OD-od08-h19
description: |
  **Skill:**
---

**Skill:**  
If the order was placed via the app (c) **AND** the merchandise subtotal is ≥ CNY 200 (d), apply **"Free shipping"**.  

**Observations from H19:**  
- `c` (app) and `d` (subtotal ≥ 200) are both **true** → triggers "Free shipping".  
- Other facts (`a`, `e`) are true but not part of this condition.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., `e` + `f`, or `a` + `b`) also map to "Free shipping"? Not ruled out here.  
- The exact structure of the three conditions remains partially unknown, but this rule is **confirmed** by H19.  

**Instance-Specific Guidance:**  
Prioritize checking `c` and `d` first for "Free shipping". If both are true, apply it immediately.
