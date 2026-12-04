---
name: OD-od03-h13
description: |
  **Skill for Instance H13:**
---

**Skill for Instance H13:**

- **Observations:**  
  - The order was placed via the app (`c = true`).  
  - Merchandise subtotal ≥ CNY 200 (`d = true`).  
  - The order includes a store-brand item (`e = true`).  
  - Prior orders exist (`a = false`), membership is "Regular customer" (`b = false`), and order day is Wednesday (`f = false`).  

- **Condition Evaluation:**  
  The first applicable condition is likely **`c AND d`** (app + subtotal ≥ 200), which maps to **"Free shipping"**. This overrides the default "No promotion" because the conditions are met.  

- **Unresolved Alternatives:**  
  - The combination `d AND e` (subtotal ≥ 200 + store-brand item) could also trigger a promotion (e.g., "Double points"), but this is untested here.  
  - The feedback rules out "No promotion" but does not confirm which of the other three labels is correct.  

- **Guidance:**  
  Prioritize checking **`c AND d`** first. If true, apply **"Free shipping"**. If false, evaluate other conditions.  

**Supporting Trajectory ID:** H13.
