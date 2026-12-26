---
name: HT-ht06-h10
description: |
  **Skill:**
---

**Skill:**  
If the lead guest arrives at or after 22:00 on the check-in date (condition **d** is true), select **Qinglan Hotel**.  

**Observations from H10:**  
- Arrival at 00:20 (next day) satisfies **d = true**.  
- Other conditions (a, c, e, f) are false; **b** is true (train), but **d** is evaluated first.  
- Correct label **Qinglan Hotel** confirms the rule for **d = true**.  

**Unresolved Alternatives:**  
- No evidence yet links **b = true** (train) to a specific hotel.  
- **d = true** is the only confirmed trigger for Qinglan Hotel in this instance.
