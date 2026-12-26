---
name: HT-ht09-h05
description: |
  **Provisional Skill for Condition d → Songting Hotel**
---

**Provisional Skill:**  
Define the hotel mapping for condition **d** (arrival at or after 22:00 on check-in date).  

**Observations:**  
- In **H05**, arrival at 22:30 (d = true) triggered the selection of Songting Hotel via the shared evaluation process.  
- Conditions **a** (meeting before 09:00) and **b** (intercity train) were false, but **d** was the first true condition.  
- Other conditions (e.g., **e** or **f**) were not tested here, as **d** resolved the choice.  

**Unresolved Alternatives:**  
- No evidence yet links **d** to other hotels or rules out **d** as the sole determinant.  
- Future cases must confirm whether **d** consistently maps to Songting or if other conditions override it.  

**Instance-Specific Guidance:**  
When condition **d** is true, delegate hotel selection to the shared evaluation process with the mapping:  
[reuse skill: evaluate-conditions-select-hotel | when: condition d is true | provides: Songting Hotel]

**Workflow:**  
1. Check if condition **d** (arrival at or after 22:00 on check-in date) is true.  
2. If true, trigger the shared evaluation process with the mapping to **Songting Hotel**.  
3. If false, proceed to evaluate other conditions via the shared process.  

**Verification:**  
- Confirm condition **d** was evaluated correctly.  
- Ensure the shared process correctly maps **d** to **Songting Hotel**.  
- Validate no higher-priority condition (a–c) was true and overridden this mapping.
