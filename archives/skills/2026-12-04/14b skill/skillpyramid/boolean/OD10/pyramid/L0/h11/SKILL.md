---
name: OD-od10-h11
description: |
  **Skill:**
---

**Skill:**  
When the merchandise subtotal is at least CNY 200 **and** the order includes a store-brand item (conditions **d** and **e**), the promotion is **"CNY 20 off"**. This overrides the incorrect submission of "Double points" (which would have required a different condition, such as **a AND b AND c**, but **c** is false here).  

**Observations:**  
- **d** (subtotal ≥ CNY 200) and **e** (store-brand item) are both true.  
- **a** (first order) and **b** (Member) are also true but do not trigger the promotion in this case.  
- **c** (app order) and **f** (weekend) are false.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which combination maps to "CNY 20 off") is inferred from the feedback.  
- Other conditions (e.g., **a AND b** or **d AND e AND f**) remain untested but are ruled out by the input data.  

**Instance-Specific Guidance:**  
For orders with **d** and **e** true, prioritize **"CNY 20 off"**. Avoid assuming "Double points" applies unless **a**, **b**, and **c** are all true.
