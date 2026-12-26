---
name: OD-od12-h07
description: |
  **Provisional Skill for Instance H07**
---

**Provisional Skill for Instance H07**  
- **Observation**: When `membership_status = "Member"` (fact **b** is true), the promotion is **"CNY 20 off"** (confirmed by correct submission in H07).  
- **Inference**: The first evaluated condition likely checks for **b** alone, mapping to **"CNY 20 off"**.  
- **Unresolved Alternatives**: Other conditions (e.g., involving `d`, `e`, or `f`) may override this if they apply, but no conflicting evidence exists in this case.  
- **Guidance**: Prioritize **"CNY 20 off"** when `b` is true, unless another condition (e.g., `d` or `e`) is met first.  

**Cited Trajectory**: H07 (b = true, others false → "CNY 20 off" correct).
