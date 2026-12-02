---
name: MX-mx07-h14
description: |
  **Skill:**
---

**Skill:**  
When a customer's business is affected (b) and a deadline is stated (d), the priority is **P1**, even if the sender is an executive (e) but does not explicitly request urgent action (f). This overrides condition 3 (c AND d) because condition 2 is evaluated first.  

**Observations:**  
- **b** (customer's business affected) and **d** (deadline stated) are true, satisfying condition 2 → **P1**.  
- **c** (no workaround) and **d** (deadline) would trigger condition 3 (P2), but condition 2 takes precedence.  
- **e** (sender is executive) is true, but **f** (urgent request) is false, so condition 2 is satisfied via **b AND d**.  

**Unresolved Alternative:**  
If a deadline (d) is paired with a workaround (c) but not a business impact (b), condition 3 might apply. However, in this case, **b** and **d** dominate.  

**Instance Guidance:**  
Prioritize **P1** when both business impact (b) and a deadline (d) are present, even with an executive sender (e) and no explicit urgency (f).
