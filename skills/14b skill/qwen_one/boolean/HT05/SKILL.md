

### Reusable Skill for Hotel Selection

**Rule:**  
If the lead guest arrives **after 22:00 on the check-in date** (d = true) **and** either:  
- the stay is for **3 consecutive nights** (c = true), **or**  
- the arrival is by **train** (b = true),  
then select **Qinglan Hotel**.  

Otherwise, if the meeting starts **before 09:00** (a = true) **and** there are **at least two travelers** (f = true), select **Hechuan Hotel**.  

If the lead guest is visiting for the **first time** (e = true) **and** the arrival is by **train** (b = true), select **Yunbo Hotel**.  

**Default:** Select **Songting Hotel** if none of the above conditions are met.  

---

### Supporting Trajectory IDs  
- **Qinglan Hotel**: H02, H13, H20 (d + c or d + b)  
- **Hechuan Hotel**: H03 (a + f), H11 (a + e)  
- **Yunbo Hotel**: H12 (d + b + e), H17 (a + b + e)  
- **Songting Hotel**: Default for cases not matching above (e.g., H01, H04, H05)  

### Unresolved Alternatives  
- **Hechuan Hotel** selection sometimes conflicts with the rule (e.g., H11 has a = true but f = false, yet it was correct).  
- **Yunbo Hotel** may depend on additional factors not fully captured by the current conditions.  

This skill balances observed patterns and accounts for the most consistent cases, while acknowledging ambiguities in edge scenarios.