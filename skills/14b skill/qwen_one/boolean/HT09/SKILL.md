

### Reusable Skill for Hotel Selection

**Rule:**  
Evaluate the following conditions in order. The first true condition determines the hotel choice. If none apply, use the default.

1. **If the lead guest's first meeting starts before 09:00 on the day after check-in (a = true)** → **Songting Hotel**.  
   - *Example:* H02 (meeting at 08:30) → Songting.  
   - *Counterexample:* H06 (meeting at 08:30, but feedback false).  

2. **If the lead guest is visiting the city for the first time (e = true) AND arrives at or after 22:00 on the check-in date (d = true)** → **Qinglan Hotel**.  
   - *Example:* H01 (first visit + arrival at 22:30) → Qinglan.  
   - *Counterexample:* H07 (first visit + arrival at 19:30) → Yunbo (suggests d = true is critical).  

3. **If at least two people are on the trip (f = true) AND the stay is at least three consecutive nights (c = true)** → **Yunbo Hotel**.  
   - *Examples:* H07 (2 travelers + 3 nights) → Yunbo; H19 (2 travelers + 3 nights) → Yunbo.  

**Default:**  
If none of the above conditions apply → **Hechuan Hotel**.  
- *Examples:* H18 (alone + 3 nights) → Hechuan; H20 (alone + 2 nights) → Hechuan.  

---

### Unresolved Alternatives  
- **H05** (f = true, d = true, but e = false) → Submitted **Songting** (correct), but no condition explicitly covers this case.  
- **H06** (a = true, d = false) → Submitted **Songting** (incorrect), suggesting a = true may not always trigger Songting if d = false.  

**Note:** The rule for **a = true** (Songting) appears to be **incomplete** without considering **d = true**. Further data is needed to refine this condition.