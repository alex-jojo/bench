---
name: MX-mx09-h01
description: |
  Provisional Skill for Priority Assignment
---

### Provisional Skill for Priority Assignment

**Observation:**  
When the sender is an executive (fact **e**), the priority is **P0**, regardless of other facts. This is supported by **H01**, where the COO (an executive) sent the email, and the correct label was **P0**.

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., **a**, **b**, **d**) could override **e** in cases where **e** is true but other facts suggest lower urgency.  
- No evidence yet confirms whether **e** always triggers **P0** or if exceptions exist (e.g., if the executive explicitly requests non-urgent action).  

**Instance-Specific Guidance:**  
- If **e** is true (sender is an executive), assign **P0** immediately.  
- If **e** is false, evaluate subsequent conditions (e.g., **a**, **b**, **d**, **c**, **f**) in order, defaulting to **P3** if none apply.  

**Supporting Trajectory ID:**  
- H01 (sender is COO → P0).
