---
name: HT-ht02-h13
description: |
  **Skill Induction:**
---

**Skill Induction:**  
When the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (**a = true**), the **Songting Hotel** is selected. This is confirmed by the example where **a = true** (meeting at 08:30) and the correct label was **Songting Hotel**.  

**Unresolved Alternatives:**  
- If **d = true** (arrival at or after 22:00 on check-in date), the hotel might be determined by another condition (e.g., **Yunbo Hotel** or **Qinglan Hotel**), but this requires further examples.  
- If **e = true** (first visit) and **a = false**, the hotel could still depend on **d** or **b** (train travel), but the example does not clarify this.  

**Instance-Specific Guidance:**  
- **a = true** → **Songting Hotel** (as in H13).  
- **a = false** and **d = true** → Requires evaluating **d** or **e** (e.g., **Yunbo Hotel**).  
- **f = false** (single traveler) does not affect the hotel choice directly, but it invalidates **f** as a condition.  

**Note:** The mapping of conditions to hotels is not fully determined here, but the example confirms that **a = true** leads to **Songting Hotel**. Other conditions (e.g., **d**, **e**) may apply in different scenarios.
