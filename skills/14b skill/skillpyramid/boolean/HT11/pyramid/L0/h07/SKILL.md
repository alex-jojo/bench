---
name: HT-ht11-h07
description: |
  **Skill for Instance H07**
---

**Skill for Instance H07**  
If the lead guest arrives at the hotel **after 22:00 on the check-in date** (condition **d**), select **Yunbo Hotel**.  

**Observations:**  
- In H07, arrival at 22:30 (true for **d**) triggered **Yunbo Hotel**.  
- Other conditions (e.g., **f** = 2+ travelers, **e** = not first visit) were **not evaluated first** in this case.  
- **Unresolved alternatives:** The mapping of **d** → **Yunbo Hotel** is confirmed, but other conditions (e.g., **a**, **b**, **c**) may still apply in different scenarios.  

**Instance-specific guidance:** Prioritize **d** (arrival after 22:00) as the primary trigger for **Yunbo Hotel**.
