---
name: HT-ht04-h14
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (condition **b = true**), **do not** select **Hechuan Hotel**. This case confirms that **Hechuan Hotel** is incorrect when **b** is true (as in H14), but the correct mapping for **b = true** remains unresolved.  

**Observations:**  
- **b = true** (high-speed train is the final leg).  
- **e = false** (lead guest has visited before).  
- **d = false** (arrival at 19:30 < 22:00).  
- **a = false** (meeting at 09:30 ≥ 09:00).  
- **c = false** (1-night stay < 3 nights).  
- **f = false** (only one traveler).  

**Unresolved Alternatives:**  
- The correct hotel for **b = true** is not Hechuan Hotel (as per H14's feedback).  
- No other conditions (a, c, d, e, f) are true in this case, so the default applies. The default mapping remains unknown.  

**Instance-Specific Guidance:**  
When **b = true**, avoid **Hechuan Hotel**. Verify the default hotel mapping if no other conditions apply.
