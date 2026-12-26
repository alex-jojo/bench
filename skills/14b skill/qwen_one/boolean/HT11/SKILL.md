

### Reusable Skill for Hotel Selection

**Rule:**  
If the lead guest is visiting the city for the **first time** (e = true), select **Hechuan Hotel**.  
Otherwise, if the lead guest arrives **after 22:00** on the check-in date (d = true), select **Hechuan Hotel**.  
Otherwise, if the lead guest arrives by **train** (b = true) and the trip includes **two or more travelers** (f = true), select **Yunbo Hotel**.  
Otherwise, use the **default** (Qinglan Hotel).

**Supporting Trajectories:**  
- **H01, H04, H10, H20** (e = true → Hechuan)  
- **H06, H14, H15** (d = true or c = true → Hechuan)  
- **H07, H09, H16** (b = true and f = true → Yunbo)  

**Unresolved Alternatives:**  
- Cases where **c = true** (3+ nights) but **e = false** and **d = false** (e.g., H16) may conflict with the rule, suggesting additional conditions (e.g., **b** or **f**) might override **c**.  
- The **default** (Qinglan Hotel) is not explicitly observed in feedback but inferred from missing conditions.  

**Instance-Specific Guidance:**  
- Prioritize **e** and **d** over **c** and **f** for Hechuan/Yunbo selection.  
- **b** and **f** together strongly indicate **Yunbo Hotel**.  
- If all else fails, default to **Qinglan Hotel**.