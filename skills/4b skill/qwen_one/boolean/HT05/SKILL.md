

**Skill: Hotel Selection Based on Arrival Method and Meeting Time**

**Rule:**  
If the lead guest arrives by **train** (b = true) and the meeting starts **before 09:00** (a = true), select **Songting Hotel**.  
If the lead guest arrives by **coach** (b = false) and the meeting starts **before 09:00** (a = true), select **Qinglan Hotel**.  
If the lead guest arrives by **train** (b = true) and the meeting starts **after 09:00** (a = false), select **Hechuan Hotel**.  
If the lead guest arrives by **coach** (b = false) and the meeting starts **after 09:00** (a = false), select **Hechuan Hotel**.  
If the stay is for **three consecutive nights** (c = true) and the hotel arrival is **at or after 22:00** (d = true), select **Yunbo Hotel**.  
Otherwise, default to **Hechuan Hotel** (if the lead guest has visited the city before) or **Qinglan Hotel** (if the lead guest is visiting for the first time).

**Instance-Specific Guidance:**  
- For **train arrivals** with a **pre-09:00 meeting**, prioritize **Songting Hotel**.  
- For **coach arrivals** with a **pre-09:00 meeting**, prioritize **Qinglan Hotel**.  
- For **train arrivals** with a **post-09:00 meeting**, use **Hechuan Hotel** unless the stay meets the three-night and 22:00 criteria.  
- If the stay is **three nights** and the arrival is **after 22:00**, use **Yunbo Hotel**.  
- For **first-time visitors**, default to **Qinglan Hotel** unless overridden by other conditions.  

**Unresolved Alternatives:**  
- Cases where the lead guest has visited the city before and arrives by train with a post-09:00 meeting may still require **Hechuan Hotel** but could also involve **Yunbo Hotel** if the stay meets the three-night and 22:00 criteria.  
- Conflicts arise when the stay is not three nights but the arrival is after 22:00, requiring further clarification on the default rule.  

**Example Application:**  
- **H02**: Train arrival (b = true), pre-09:00 meeting (a = true) → **Songting Hotel** (correct).  
- **H04**: Train arrival (b = true), pre-09:00 meeting (a = true) → **Songting Hotel** (correct).  
- **H05**: Train arrival (b = true), post-09:00 meeting (a = false) → **Hechuan Hotel** (correct).  
- **H16**: Arrival after 22:00 (d = true), one-night stay (c = false) → **Yunbo Hotel** (correct).  

This rule set aligns with the feedback patterns from the provided examples.