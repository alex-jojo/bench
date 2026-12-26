---
name: OD-od09-h10
description: |
  **Skill for Instance H10**
---

**Skill for Instance H10**  
If the order is placed via the app **and** the merchandise subtotal is ≥ CNY 200, the promotion is **"Double points"**.  

**Supporting Observations**:  
- **c (App)** and **d (Subtotal ≥ 200)** are true in this case, triggering the condition that maps to "Double points".  
- Other conditions (e.g., **a**, **b**, **e**, **f**) are false, ruling out alternative promotions.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is inferred (e.g., `c AND d` → "Double points"), but other combinations (e.g., `c OR d`) could also produce the same result.  
- No evidence confirms whether **f (weekend)** or other facts influence the default case.  

**Future Guidance**:  
Prioritize checking **order channel** and **subtotal** first for "Double points". If both are true, apply the promotion. Otherwise, evaluate other conditions.
