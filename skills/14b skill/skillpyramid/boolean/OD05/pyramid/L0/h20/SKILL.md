---
name: OD-od05-h20
description: |
  **Skill for Instance H20**
---

**Skill for Instance H20**  
If the order was placed via the app (`c = true`) **and** the merchandise subtotal is ≥ CNY 200 (`d = true`), apply **"Free shipping"**. This takes precedence over other conditions.  

**Observations**  
- `c` (app) and `d` (subtotal ≥ 200) are both true.  
- The submitted label "Double points" was incorrect because the first applicable condition (app + subtotal) triggers "Free shipping" instead.  

**Unresolved Alternatives**  
- The exact grouping of facts into conditions is inferred based on this case. Other combinations (e.g., `e` + `f` for "Double points") may still apply in different scenarios but are overridden here.  

**Instance-Specific Guidance**  
Prioritize conditions that combine `c` (app) and `d` (subtotal) for "Free shipping" when both are true.
