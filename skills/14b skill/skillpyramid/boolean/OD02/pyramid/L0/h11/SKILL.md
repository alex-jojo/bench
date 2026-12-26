---
name: OD-od02-h11
description: |
  **Provisional Skill for Instance H11**
---

**Provisional Skill for Instance H11**  
- **Observations**:  
  - **e** (store-brand item) and **f** (weekend order) are **true**.  
  - **a** (first order), **b** (member), **c** (app), and **d** (subtotal ≥ 200) are **false**.  
  - Submitted label "CNY 20 off" was **incorrect**, ruling out any condition tied to that label.  

- **Inference**:  
  The promotion likely depends on **e AND f** (store-brand item + weekend order). Since this combination is true, the correct label is **not** "No promotion" or "CNY 20 off." The remaining options are "Double points" or "Free shipping."  

- **Unresolved Alternatives**:  
  - Cannot confirm whether **e AND f** maps to "Free shipping" or "Double points" without further data.  
  - The rule for "CNY 20 off" (e.g., subtotal ≥ 200) is explicitly **false** here, so it is ruled out.  

- **Instance-Specific Guidance**:  
  Prioritize conditions involving **e** (store-brand item) and **f** (weekend) for promotions. Avoid assuming "CNY 20 off" applies unless **d** (subtotal ≥ 200) is true.  

**Supporting Trajectory**: H11 (feedback confirms "CNY 20 off" is invalid).
