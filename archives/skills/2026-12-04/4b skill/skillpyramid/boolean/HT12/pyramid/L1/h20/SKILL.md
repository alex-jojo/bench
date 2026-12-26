---
name: HT-ht12-h20
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: ConditionEvaluator | when: evaluating hotel selection based on conditions a-f | provides: sequential condition evaluation for hotel selection]

**Explanation:**  
In the provided example, the lead guest’s first meeting is at 08:30 (before 09:00), satisfying condition **a**. This triggers the selection of **Songting Hotel**. The other conditions (e.g., train travel, first visit, arrival time) were not the first true condition, so they did not override the decision.  

**Unresolved Alternatives:**  
- If **b** (train travel) is true, the hotel might differ (e.g., Yunbo Hotel).  
- If **d** (arrival at or after 22:00) is true, the hotel could also vary.  
- The default (e.g., Qinglan Hotel) applies only if none of the three conditions are met.  

**Instance-Specific Guidance:**  
Check **a** first. If true, **Songting Hotel** is correct. Otherwise, evaluate **b** or **d** based on the scenario.
