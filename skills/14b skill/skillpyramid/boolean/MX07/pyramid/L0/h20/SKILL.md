---
name: MX-mx07-h20
description: |
  **Skill:**
---

**Skill:**  
When evaluating email priority, check conditions in order. If a deadline (d) or explicit urgency (f) is present, assign **P1** immediately. Even if a service failure (a) exists, the presence of **d** or **f** takes precedence over lower conditions.  

**Observations from H20:**  
- **d** (deadline: 09:00 on 11/10) and **f** (explicit urgency) are both true → triggers **P1**.  
- The initial submission of **P2** was incorrect because **condition 2** (d OR f) was met, overriding the third condition (a OR b OR c).  

**Unresolved Alternatives:**  
- Could **e** (executive sender) influence priority? No, as the policy does not explicitly link **e** to priority unless via **f** (which is already considered).  
- **a** (service failure) alone would not trigger P0 without **b** and **c**.  

**Instance-Specific Guidance:**  
Always prioritize **d** or **f** over other factors. In H20, the deadline and urgency request directly justify **P1**.
