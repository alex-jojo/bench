---
name: OD-od10-h08
description: |
  **Skill for Instance H08**
---

**Skill for Instance H08**  
- **Observations**:  
  - The three conditions likely are:  
    1. `b AND d` (Membership + subtotal ≥ CNY 200)  
    2. `c OR e` (App order or store-brand item)  
    3. `f AND a` (Weekend + first order)  
  - All three conditions were false in this case:  
    - `b` (Member) is true, but `d` (subtotal ≥ 200) is false → Condition 1 fails.  
    - `c` (App) and `e` (store-brand) are both false → Condition 2 fails.  
    - `f` (Saturday) is true, but `a` (first order) is false → Condition 3 fails.  
  - Default "No promotion" applies.  

- **Unresolved Alternatives**:  
  - Other condition groupings (e.g., `b OR f`, `d AND e`, `c OR a`) are not ruled out by this data.  
  - Cannot confirm if promotions like "Double points" or "CNY 20 off" are tied to untested combinations.  

- **Instance-Specific Guidance**:  
  - If a customer is a Member but does **not** meet the CNY 200 subtotal, and has no app orders or store-brand items, and is not a first-order customer, the default "No promotion" applies.  
  - Test conditions involving `b` (Membership) with other facts (e.g., `b AND f`) in future cases to refine rules.  

**Supporting Trajectory ID**: H08
