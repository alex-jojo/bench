---
name: HT-ht02-h05
description: |
  **Skill Induction for Instance H05**
---

**Skill Induction for Instance H05**  
**Observations:**  
- **Condition a** (meeting before 09:00) is **true** (08:20).  
- **Condition b** (arrival by train) is **true**.  
- **Condition d** (arrival ≥22:00) is **true** (23:10).  
- **Condition c** (≥3 nights) is **true** (5 nights).  
- **Condition e** (first visit) is **false** (visited before).  
- **Condition f** (≥2 people) is **false** (traveling alone).  

**Key Rule:**  
If a **meeting starts strictly before 09:00 on the day after check-in** (Condition a), the contract hotel is **Qinglan Hotel**. This is supported by the correct submission in H05, where the meeting at 08:20 triggered the selection of Qinglan Hotel.  

**Unresolved Alternatives:**  
- Conditions **b** (train arrival) and **d** (arrival after 22:00) are also true, but **a** takes precedence in the ordered conditions.  
- The default option is not explicitly tested here.  

**Instance-Specific Guidance:**  
Prioritize **Condition a** (early meeting time) over other factors when selecting the hotel. If **a** is true, **Qinglan Hotel** is the required choice.
