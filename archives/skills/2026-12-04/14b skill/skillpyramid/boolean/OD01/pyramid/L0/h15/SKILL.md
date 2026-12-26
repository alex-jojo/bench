---
name: OD-od01-h15
description: |
  **Provisional Skill for Instance H15**
---

**Provisional Skill for Instance H15**  
When a customer is a **Member** (b) and places an order on **Saturday or Sunday** (f), the promotion applied is **"CNY 20 off"**.  

**Observations from H15**:  
- The customer is a **Member** (b = true).  
- The order was placed on **Saturday** (f = true).  
- The submitted label **"Double points"** was incorrect, ruling out that promotion for this combination of facts.  

**Unresolved Alternatives**:  
- Other conditions (e.g., involving **d** or **e**) are untested here, as the subtotal (CNY 86) and product brands (third-party) do not meet their thresholds.  
- The **default** label ("No promotion") is not triggered, as at least one condition (b AND f) is true.  

**Instance-Specific Guidance**:  
- If **b AND f** are true, apply **"CNY 20 off"**.  
- Avoid assuming **"Double points"** applies unless other conditions (e.g., **a** or **c**) are met.  

**Supporting Trajectory**: H15 (incorrect submission of "Double points" confirms this rule).
