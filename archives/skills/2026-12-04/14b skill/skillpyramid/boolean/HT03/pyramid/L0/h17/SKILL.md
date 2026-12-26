---
name: HT-ht03-h17
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**

When the lead guest's first meeting starts strictly before 09:00 on the morning after check-in **(a = true)**, prioritize **Songting Hotel**. This overrides other conditions (e.g., arrival time or train travel), as **a** is evaluated first. 

**Observations from H17:**
- **a = true** (meeting at 08:20) → **Songting Hotel** is correct.
- **Submitted: Hechuan Hotel** → Incorrect because **a** takes precedence over **b** (train travel) or **d** (arrival after 22:00). 

**Unresolved Alternatives:**  
If **a** were false, **d** (arrival after 22:00) would trigger **Yunbo Hotel**, and **b** (train travel) would trigger **Hechuan Hotel**. However, **a** being true here rules out all other conditions.  

**Instance-Specific Guidance:**  
Always check **a** first. If true, select **Songting Hotel** regardless of other factors.
