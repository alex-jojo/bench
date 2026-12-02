

**Skill for Hotel Selection:**

**Rule:**  
1. **If** the lead guest is visiting for the first time (**e = true**) and arrives by **train (b = true)**, select **Qinglan Hotel**.  
2. **If** the lead guest is visiting for the first time (**e = true**) and arrives by **flight (b = false)**, select **Songting Hotel**.  
3. **If** the lead guest has visited before (**e = false**) and arrives by **train (b = true)**, select **Songting Hotel**.  
4. **If** the lead guest has visited before (**e = false**) and arrives by **flight (b = false)**, select **Hechuan Hotel** **only if** the arrival is after **22:00 (d = true)**.  
5. **Default**: If none of the above apply, select **Yunbo Hotel**.  

**Unresolved Alternatives:**  
- Cases where **d = true** but **e = false** and **b = true** (e.g., H07) may require further differentiation between **Songting** and **Hechuan** based on meeting times or other factors.  
- Cases where **e = true** and **b = false** but **d = false** (e.g., H16) consistently select **Songting**, but this may not hold universally.  

**Guidance:**  
Prioritize **e** and **b** first. If **d = true** and **e = false**, default to **Hechuan** unless other conditions override. Use **Yunbo** as a fallback when all other conditions are unmet.  

**Supporting Trajectories:**  
- H02 (e=true, b=true → Qinglan), H03 (e=false, b=true → Songting), H06 (e=false, b=false, d=true → Hechuan), H13 (e=false, b=false, d=true → Hechuan), H16 (e=true, b=false → Songting).