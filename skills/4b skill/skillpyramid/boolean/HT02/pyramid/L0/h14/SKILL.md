---
name: HT-ht02-h14
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's final intercity leg is a train (condition b is true), the hotel is **Hechuan Hotel**. This is confirmed by the example where the lead guest took a high-speed train (b = true) and the correct hotel was Hechuan.  

**Explanation:**  
- **Condition b** (train) is true in the example, overriding other conditions (a, c, d, e, f).  
- The hotel selection for **Hechuan Hotel** is explicitly validated in this case, as the feedback confirmed the submission.  
- Other conditions (e.g., three-night stay, arrival time) are irrelevant here since condition b is the first true rule.  

**Unresolved Alternatives:**  
- If the lead guest arrives by car or flight, condition b is false, and the hotel might be determined by other rules (e.g., condition c or d).  
- The example does not clarify how hotels are chosen when multiple conditions are true (e.g., b and c).  

**Instance-Specific Guidance:**  
- Prioritize **condition b** (train) over others when it applies.  
- If the lead guest is alone (f = false), this does not affect the hotel choice in this case.
