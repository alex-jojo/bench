---
name: HT-ht06-h17
description: |
  **Skill:** When condition **b** (lead guest's final intercity leg is a train) is true, the contract hotel is **Qinglan Hotel**.
---

**Skill:** When condition **b** (lead guest's final intercity leg is a train) is true, the contract hotel is **Qinglan Hotel**.  

**Observations:**  
- The input satisfies **b** (high-speed train) and **f** (3 travelers).  
- Conditions **a, c, d, e** are false.  
- The first true condition is **b**, leading to the selection of **Qinglan Hotel**.  

**Unresolved Alternatives:**  
- If **b** were false, the hotel would depend on other conditions (e.g., **d** for arrival time or **f** for group size).  
- The example confirms **Qinglan Hotel** under **b**, but no other conditions in this case override it.  

**Instance-Specific Guidance:**  
- Prioritize **b** (train) over other conditions.  
- When **b** is true, **Qinglan Hotel** is the required choice.
