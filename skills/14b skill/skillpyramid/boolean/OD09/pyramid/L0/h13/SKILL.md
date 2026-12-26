---
name: OD-od09-h13
description: |
  **Provisional Skill for Instance H13**
---

**Provisional Skill for Instance H13**  
If the customer is a first-time order (a), a member (b), and placed the order on a weekend (f), then apply **"CNY 20 off"**.  

**Observations:**  
- Trajectory H13 confirms this rule: `a` (prior orders = 0), `b` (Member), and `f` (Saturday) triggered "CNY 20 off".  
- Other facts (`c`, `d`, `e`) are irrelevant here (e.g., `d` is false, `e` is true but not part of this condition).  

**Unresolved Alternatives:**  
- The exact condition structure (e.g., whether `a AND b AND f` is the first condition) is inferred from this single case. Other combinations (e.g., `b AND e AND f`) remain untested.  
- No evidence yet links `e` (store-brand item) to promotions in this instance.  

**Instance-Specific Guidance:**  
Prioritize checking `a`, `b`, and `f` first for "CNY 20 off" in future cases. If all three are true, apply this promotion.
