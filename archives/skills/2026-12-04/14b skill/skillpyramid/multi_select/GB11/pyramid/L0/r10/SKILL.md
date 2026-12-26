---
name: multi-select-gb11-r10
description: |
  Gift Box Packing Skill (Provisional)
---

### Gift Box Packing Skill (Provisional)

#### Applicability Rules  
- **Item `c` (Birthday card):** Required if `birthday` is true.  
  - *Evidence:* Trajectory R10 included `c` when `birthday: true`.  
- **Item `e` (Decorative ribbon):** Required if `gift_wrap` is true.  
  - *Evidence:* Trajectory R10 included `e` when `gift_wrap: true`.  
- **Items `a` (Tea), `b` (Cookies), `d` (Tasting sample):** Required if `gift_wrap` is true and `birthday` is true.  
  - *Evidence:* Trajectory R10 included these items when both `gift_wrap: true` and `birthday: true`.  
  - *Uncertainty:* No other trajectories confirm or refute this two-attribute condition.  

#### Procedure  
1. Pack `c` (Birthday card) if `birthday: true`.  
2. Pack `e` (Decorative ribbon) if `gift_wrap: true`.  
3. Pack `a`, `b`, and `d` if both `gift_wrap: true` and `birthday: true`.  
4. Seal the box once all required items are packed.  

#### Unresolved Cases  
- **Items `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster):** No evidence in R10 or other trajectories confirms inclusion or exclusion conditions.  
- **Interaction between `member`, `first_order`, or `courier`:** No observed impact on item selection in this trajectory.  

#### Constraints  
- A single trajectory cannot establish universal rules.  
- Alternative explanations (e.g., `a`, `b`, `d` might be standard gift items regardless of attributes) remain possible.  

---  
**Cited Trajectory:** R10 (successful outcome with `birthday: true`, `gift_wrap: true`).
