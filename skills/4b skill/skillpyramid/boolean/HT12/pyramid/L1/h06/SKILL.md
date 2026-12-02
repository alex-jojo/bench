---
name: HT-ht12-h06
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: ConditionEvaluator | when: condition a is true | provides: hotel selection based on first true condition]

**Explanation:**  
In the given example, the meeting starts at 08:30 (before 09:00), satisfying **condition a** (true). This triggers the selection of **Songting Hotel** via the shared condition evaluator. The submitted label **Yunbo Hotel** was incorrect because the correct hotel for **condition a** is **Songting Hotel**.  

**Unresolved Alternatives:**  
- If **condition b** (train arrival) is true, the hotel might be **Yunbo Hotel** (but this was not the case here).  
- If **condition d** (arrival after 22:00) is true, the hotel could be **Qinglan Hotel** (but this was not applicable here).  

**Instance-Specific Guidance:**  
Prioritize **condition a** when the meeting starts before 09:00. If **condition a** is false, evaluate **condition b** (train arrival) or **condition d** (arrival time), and use the default if all are false.
