---
name: OD-od04-h15
description: |
  **Skill for Instance H15:**
---

**Skill for Instance H15:**  
If the order was placed via the app **AND** the subtotal is ≥CNY200 (facts **c** and **d**), then "Free shipping" applies. This overrides the default "No promotion" because the conditions are met, even though the customer is not a member (**b** is false) and lacks store-brand items (**e** is false).  

**Unresolved Alternatives:**  
- The order also meets **a** (first order) and **f** (weekend), which might trigger "Double points" if those facts were prioritized in the conditions. However, the feedback confirms the correct label is not "No promotion," so at least one condition must be true.  

**Instance-Specific Guidance:**  
Prioritize conditions involving **c** (app) and **d** (subtotal ≥200) first, as they are satisfied here. Avoid assuming "No promotion" when other conditions are met, even if membership (**b**) or store-brand items (**e**) are absent.  

**Supporting Trajectory ID:** H15 (feedback confirms "No promotion" is incorrect).
