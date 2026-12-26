---
name: HT-ht06-h05
description: |
  **Skill:** When condition **a** (meeting starts strictly before 09:00 on the day after check-in) is true, the **Yunbo Hotel** is selected. This is confirmed by the example where the meeting at 08:30 (before 09:00) led to the correct label \"Yunbo Hotel.\
---

**Skill:** When condition **a** (meeting starts strictly before 09:00 on the day after check-in) is true, the **Yunbo Hotel** is selected. This is confirmed by the example where the meeting at 08:30 (before 09:00) led to the correct label "Yunbo Hotel."  

**Unresolved Alternative:** If condition **b** (train arrival) is true, the hotel might be **Hechuan Hotel** (untested in this case). The example only validates condition **a** as the trigger.  

**Instance-Specific Guidance:**  
- **Condition a** (meeting time) takes precedence in this scenario.  
- **Conditions b, c, d, e, f** are all true but not evaluated due to **a** being the first true condition.  
- **Default** (if all three conditions are false) would map to another hotel, but this case does not require it.  

**Label Mapping Hypothesis:**  
- **a → Yunbo Hotel**  
- **b → Hechuan Hotel**  
- **c → Qinglan Hotel**  
- **Default → Songting Hotel**  

This structure aligns with the example's correct feedback.
