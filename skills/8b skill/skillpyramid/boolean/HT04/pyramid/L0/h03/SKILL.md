---
name: HT-ht04-h03
description: |
  **Skill:**
---

**Skill:**  
If the lead guest arrives by train (condition **b** is true), select **Songting Hotel**.  

**Observations:**  
- In the instance, **b** (train arrival) was true, and the correct label was **Songting Hotel**, confirming this mapping.  
- Conditions **a** (meeting before 09:00) and **c** (three consecutive nights) were false, so **b** was the first true condition.  
- The default (d, e, f) was not triggered, as **b** was true.  

**Unresolved Alternatives:**  
- If **b** were false, the default might map to another hotel, but this instance does not provide evidence.  
- The arrival time (d) and prior visit (e) are not tested here, as **b** took precedence.  

**Guidance:**  
Prioritize **b** (train arrival) as the primary condition for selecting **Songting Hotel**. Verify if other conditions (e.g., **d**) could override it in future cases, but current data does not confirm this.
