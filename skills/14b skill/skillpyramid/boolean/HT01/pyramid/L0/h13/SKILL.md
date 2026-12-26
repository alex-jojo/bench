---
name: HT-ht01-h13
description: |
  **Skill Induction for Instance H13**
---

**Skill Induction for Instance H13**  
**Observation:** When the lead guest is on their first visit to the destination (e = true) **and** arrives at the hotel at or after 22:00 on the check-in date (d = true), **Qinglan Hotel** is selected.  

**Evidence:**  
- Trajectory H13 confirms this: e = true (first visit), d = true (arrival at 22:30), and the correct label is Qinglan Hotel.  
- Other facts (a = false, b = true, c = false, f = false) do not conflict with this rule.  

**Unresolved Alternatives:**  
- The conditions for other hotels (e.g., Yunbo, Hechuan, Songting) are not tested here. For example, if b = true (train) and d = true, Yunbo Hotel might be selected in other cases.  
- The exact mapping of conditions to hotels requires further data to confirm.  

**Guidance for Future Cases:**  
- Prioritize checking **e AND d** first. If both are true, choose **Qinglan Hotel**.  
- If unresolved, evaluate other conditions (e.g., b, c) in order.  
- Ensure all six facts (a–f) are accounted for in the full condition set.
