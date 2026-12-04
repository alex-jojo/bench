---
name: HT-ht02-h19
description: |
  **Skill for Instance H19**
---

**Skill for Instance H19**  
If the first meeting starts strictly before 09:00 on the morning after check-in (condition **a** is true), select **Qinglan Hotel**.  

**Evidence**:  
- In H19, the meeting starts at 08:30 (true for **a**), and the correct label was Qinglan Hotel.  
- Conditions **c** (3 nights) and **d** (arrival after 22:00) are also true, but **a** is evaluated first.  

**Unresolved Alternatives**:  
- Other conditions (e.g., **c** or **d**) might map to different hotels, but this example only confirms **a → Qinglan Hotel**.  
- No feedback rules out other mappings for **c** or **d**.  

**Instance-Specific Guidance**:  
Prioritize **a** (early meeting time) over **c** or **d** when selecting Qinglan Hotel. Default mappings for other conditions remain unspecified.
