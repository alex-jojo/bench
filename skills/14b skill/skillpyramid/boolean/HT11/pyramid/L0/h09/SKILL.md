---
name: HT-ht11-h09
description: |
  **Skill for Future Cases (Instance-Specific Guidance):**
---

**Skill for Future Cases (Instance-Specific Guidance):**  
If the **first meeting starts before 09:00 on the day after check-in** (Condition **a**), choose **Yunbo Hotel**. If not, check if the **arrival is after 22:00 on the check-in date** (Condition **d**), and select **Hechuan Hotel** if true. If neither applies, check if the **lead guest used a train** (Condition **b**), and choose **Qinglan Hotel** if true. Otherwise, default to **Songting Hotel**.  

**Evidence from H09:**  
- **a** is true (meeting at 08:30) → **Yunbo Hotel** is selected.  
- **d** and **b** are also true but are **not evaluated** due to the ordered condition check (only the first true condition applies).  

**Unresolved Alternatives:**  
- Other combinations of conditions (e.g., **c**, **e**, or **f**) may influence hotel selection in different instances, but they are not tested here.  
- The mapping of conditions to hotels (a→Yunbo, d→Hechuan, b→Qinglan) is inferred from this case and may vary in other instances.
