---
name: HT-ht11-h19
description: |
  **Skill:**
---

**Skill:**  
If the lead guest’s first meeting starts strictly before 09:00 on the morning after check-in (condition **a**), select **Songting Hotel**.  

**Observations from H19:**  
- **a** is true (meeting at 08:30).  
- **b** is true (high-speed train).  
- **c** is true (3 nights).  
- **d** is true (arrival at 23:00).  
- **e** is true (first visit).  
- **f** is true (2 travelers).  

**Key Logic:**  
The three conditions are evaluated in order. Since **a** is true, the first condition applies, mapping to **Songting Hotel**. The user selected **Qinglan Hotel**, which corresponds to the **default** (e.g., if all conditions fail). However, **a** was true, so **Qinglan** was incorrect.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to hotels (e.g., **a** → **Songting**, **b** → **Yunbo**, **c** → **Hechuan**, default → **Qinglan**) must be confirmed with additional examples.  
- Ensure **a** takes precedence over **d** (arrival time) in the condition ordering.  

**Instance-Specific Guidance:**  
Prioritize **a** (early meeting) over **d** (late arrival) in condition evaluation. If **a** is true, **Songting Hotel** is required.
