---
name: OD-od01-h07
description: |
  **Skill for Instance H07**
---

**Skill for Instance H07**  
- **Observations**:  
  - `a` (first order) and `e` (store-brand item) are both **true**.  
  - `b` (member) and `f` (weekend order) are also **true**, but **a AND e** takes precedence in the condition order.  
  - `d` (subtotal ≥ 200) is **false** (only 86 CNY).  

- **Provisional Rule**:  
  The first applicable condition is **(a AND e)** → **"Double points"**. The submission of **"CNY 20 off"** (likely based on **b AND f**) is invalid because **a AND e** is evaluated first.  

- **Unresolved Alternatives**:  
  - The exact condition order is unknown, but **a AND e** must precede **b AND f** in this instance.  
  - No evidence yet confirms whether **b AND f** maps to **"CNY 20 off"** or another label.  

**Guidance for Future Cases**:  
If `a` and `e` are true, prioritize **"Double points"** over other promotions. Verify condition order explicitly if conflicting rules arise.  

**Cited Trajectory**: H07 (incorrect submission of "CNY 20 off" when "Double points" was correct).
