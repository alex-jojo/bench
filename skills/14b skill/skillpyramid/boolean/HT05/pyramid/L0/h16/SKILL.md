---
name: HT-ht05-h16
description: |
  **Skill for Instance H16:**
---

**Skill for Instance H16:**

If the **hotel arrival time is at or after 22:00 on the scheduled check-in date** (condition `d` is true), select **Yunbo Hotel**.  

**Evidence:**  
- In H16, arrival is at 00:20 on the day after check-in (i.e., **after 22:00 on the check-in date**), satisfying `d = true`.  
- This triggered the selection of **Yunbo Hotel**, confirmed by the feedback.  

**Unresolved Alternatives:**  
- Other conditions (e.g., `b` for train travel, `c` for 3+ nights) were not tested here.  
- No evidence rules out other mappings (e.g., `b` → different hotel) in this instance.  

**Guidance:**  
Prioritize condition `d` (arrival after 22:00) when evaluating. If true, choose **Yunbo Hotel**. If false, proceed to evaluate subsequent conditions.
