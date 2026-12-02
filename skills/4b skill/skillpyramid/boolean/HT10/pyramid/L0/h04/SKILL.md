---
name: HT-ht10-h04
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the required hotel is **Qinglan Hotel**.  

**Explanation:**  
In the provided example, the lead guest's meeting starts at 08:30 (before 09:00), satisfying **condition a**. This triggers the selection of **Qinglan Hotel**, as confirmed by the correct feedback. The other conditions (e.g., first visit, flight arrival, two-night stay) do not override this rule, as **condition a** is the first true condition.  

**Unresolved Alternatives:**  
- If **condition a** is false, other conditions (e.g., **b**, **c**, or **d**) may apply, but their mappings to hotels are not yet determined from the given example.  
- The default (fourth option) would apply only if all three conditions are false, but this scenario is not tested here.  

**Instance-Specific Guidance:**  
Prioritize **condition a** first. If true, select **Qinglan Hotel**. Otherwise, evaluate subsequent conditions.
