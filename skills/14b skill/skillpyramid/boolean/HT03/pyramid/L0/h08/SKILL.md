---
name: HT-ht03-h08
description: |
  **Provisional Skill for Instance H08**
---

**Provisional Skill for Instance H08**  
If the lead guest is on their **first visit** to the destination **and** their **final intercity leg is a train** (including high-speed), select **Songting Hotel**.  

**Evidence:**  
- Trajectory H08 confirms this rule: `e = true` (first visit) and `b = true` (high-speed train) map to **Songting Hotel**.  
- Other conditions (`a`, `c`, `d`, `f`) are false here, so the rule applies.  

**Unresolved Alternatives:**  
- The exact mapping of other conditions (e.g., `d` or `a`) to hotels remains untested in this case.  
- No evidence yet links `f` (group size) or `c` (nights) to hotel selection here.  

**Instance-Specific Guidance:**  
Prioritize checking for `e AND b` in future cases. If both are true, choose **Songting Hotel**. Otherwise, evaluate other conditions in order.
