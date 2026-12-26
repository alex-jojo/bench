---
name: HT-ht11-h07
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the lead guest arrives at the hotel **at or after 22:00 on the check-in date** (condition **d = true**), select **Yunbo Hotel**.  

**Observations from H07:**  
- **d = true** (arrival at 22:30 on check-in date) → **Yunbo Hotel** was correctly selected.  
- Other conditions (a = false, b = false, c = false, e = false, f = true) did not trigger earlier in the evaluation order.  

**Unresolved Alternatives:**  
- No evidence yet links other conditions (e.g., **f = true** or **e = false**) to specific hotels.  
- The default hotel (if all conditions fail) remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize **d** as the first condition to evaluate. If **d = true**, choose **Yunbo Hotel**. If **d = false**, proceed to the next condition in the ordered list.
