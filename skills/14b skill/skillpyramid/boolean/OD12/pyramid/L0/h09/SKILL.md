---
name: OD-od12-h09
description: |
  **Skill for Instance H09**
---

**Skill for Instance H09**  
When a customer is a *Member* (fact b) **and** the order was placed on a *Saturday/Sunday* (fact f), a promotion applies. This overrides the default "No promotion" label. The submitted "No promotion" was incorrect because both **b** and **f** are true, satisfying a condition that maps to one of the active promotions ("Double points", "CNY 20 off", or "Free shipping").  

**Unresolved Alternative**: The exact promotion (e.g., which of the three active options) cannot be determined from this observation alone, as the mapping of conditions to labels is not fully specified. However, the presence of **b** and **f** confirms a promotion is active.  

**Supporting Trajectory ID**: H09.
