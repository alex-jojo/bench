

**Skill:**
If the stay is for **at least three consecutive nights** (c), select **Hechuan Hotel**.  
Otherwise, if the **arrival is at or after 22:00 on the check-in date** (d), select **Yunbo Hotel**.  
Otherwise, if the **meeting starts before 09:00** (a) **and** there are **at least two travelers** (f), select **Qinglan Hotel**.  
Default to **Songting Hotel** if none apply.

---

**Instance-Specific Guidance:**
- **Prioritize condition c (3+ nights)** first, as it consistently maps to **Hechuan Hotel** in correct submissions (e.g., H01, H06, H20).
- **Condition d (arrival after 22:00)** determines **Yunbo Hotel** when c is false (e.g., H07, H09).
- **Condition a AND f (early meeting + ≥2 travelers)** maps to **Qinglan Hotel** in rare cases (e.g., H03, H12, H19).
- **Songting Hotel** is the fallback when none of the above conditions are met (e.g., H11, H18).

**Unresolved Alternatives:**
- Some cases (e.g., H09, H16) with **c true** and **d true** select **Yunbo Hotel**, suggesting **condition d might override c** in specific scenarios. Further data is needed to confirm this hierarchy.