---
name: HT-ht06-h11
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**  
If the lead guest arrives at the hotel **after 22:00 on the check-in date** (condition **d = true**) and **takes a train** (condition **b = true**), select **Yunbo Hotel**.  

**Evidence from H11:**  
- Arrival at 22:30 (d = true)  
- High-speed train (b = true)  
- Correct label: Yunbo Hotel  

**Unresolved Alternatives:**  
- Other combinations (e.g., three consecutive nights + train) might also map to Yunbo Hotel, but this case confirms the **arrival time + train** rule.  
- No evidence rules out other conditions (e.g., f = true or c = true) from triggering Yunbo Hotel in other contexts.  

**Instance-Specific Guidance:**  
Prioritize **d** (arrival after 22:00) and **b** (train) as primary triggers for Yunbo Hotel. If both are true, select Yunbo. If only one is true, defer to the next condition in the ordered list.
