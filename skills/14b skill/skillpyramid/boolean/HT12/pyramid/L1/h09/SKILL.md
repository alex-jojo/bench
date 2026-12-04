---
name: HT-ht12-h09
description: |
  **Skill:**
---

Delegate hotel selection to the standardized condition evaluation framework, which checks conditions a→b→c→d→e→f in sequence. This instance maps condition **a** (early meeting) to **Hechuan Hotel**, with other condition-to-hotel mappings defined separately.  

**Instance-specific guidance:**  
- The standardized evaluation logic determines the first true condition and maps it to the hotel label per predefined rules.  
- For this instance, condition **a** (meeting before 09:00) maps to **Hechuan Hotel**, but other mappings (e.g., **c**, **d**, **e**) are defined in the instance context.  
- If all conditions are false, the default hotel (Songting) is selected.  

[reuse skill: standardized-condition-evaluation | when: determining hotel label | provides: condition-based hotel selection]
