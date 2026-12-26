---
name: OD-od10-h13
description: |
  **Skill for Instance H13**
---

**Skill for Instance H13**  
- **Observations**:  
  - Condition 1 (`a AND c`) is **true** (first order + app).  
  - Condition 2 (`d AND e`) is **false** (subtotal ≥200 is true, but store-brand item is false).  
  - Condition 3 (`b AND f`) is **false** (non-member + weekday).  
  - Default applies only if all conditions are false.  

- **Provisional Rule**:  
  If the customer is a first-time app user (`a AND c`), **Double points** is applied **before** considering other conditions.  

- **Unresolved Alternatives**:  
  - No evidence yet links `d` (subtotal ≥200) to "Free shipping" or "CNY 20 off" in this instance.  
  - The mapping of conditions to labels (e.g., `d AND e` → "Free shipping") remains untested here.  

- **Instance-Specific Guidance**:  
  Prioritize `a AND c` → **Double points** for first-time app orders. Avoid assuming `d` triggers "Free shipping" without confirming `e` (store-brand item).  

**Supporting Trajectory ID**: H13 (incorrect submission of "Free shipping" confirmed as invalid).
