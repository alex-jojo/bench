---
name: HT-ht10-h20
description: |
  **Skill:**
---

Define hotel selection for condition **b** (train travel) as **Songting Hotel**. This skill is used by the condition-evaluation-logic when condition **b** is true, mapping train-based arrivals to Songting Hotel.  

**Instance-Specific Guidance:**  
This skill only provides the hotel selection for condition **b**. The actual evaluation of condition **b** (intercity train travel) is handled by the condition-evaluation-logic, which sequences checks for all conditions (a-f) and delegates to this skill when **b** is true.  

**Unresolved Alternatives:**  
Other conditions (e.g., arrival after 22:00, 3-night stay) are evaluated in sequence by the condition-evaluation-logic, but **b** takes precedence if true.  

--- 
[reuse skill: condition-evaluation-logic | when: condition b is true | provides: hotel selection based on ordered condition checks]
