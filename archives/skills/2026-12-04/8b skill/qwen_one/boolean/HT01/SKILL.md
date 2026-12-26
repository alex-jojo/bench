

**Skill for Hotel Selection:**

**Priority Rules:**
1. **Train Arrival (b = true):** Choose **Qinglan Hotel**.  
   *This is the most consistent pattern across multiple correct submissions (H09, H13, H14, H18, H19, H12).*

2. **Meeting Before 09:00 (a = true) and First Visit (e = true):** Choose **Hechuan Hotel**.  
   *Applies to H04, H20, and H19 (though H19's correctness may depend on other factors).*

3. **Meeting Before 09:00 (a = true) and Prior Visit (e = false):** Choose **Qinglan Hotel**.  
   *Observed in H05, where the correct label was Qinglan despite conflicting conditions.*

4. **Three Nights (c = true) and Arrival After 22:00 (d = true):** Choose **Qinglan Hotel**.  
   *Applies to H09, where arrival at 22:30 and three nights led to Qinglan.*

**Default (if none of the above):**  
- **Yunbo Hotel** (e.g., H16) or **Songting Hotel** (if no other conditions apply).  

**Unresolved Alternatives:**  
- Conflicts arise when **a = true** (meeting before 09:00) with varying outcomes (e.g., H04 vs. H05).  
- **Train arrival (b = true)** sometimes leads to **Yunbo Hotel** (H16), but this is less frequent.  

**Instance-Specific Guidance:**  
- Prioritize **train arrival (b)** as the strongest indicator for **Qinglan Hotel**.  
- Use **first visit (e)** and **meeting time (a)** to differentiate between **Hechuan** and **Qinglan**.  
- **Three nights (c)** and **arrival time (d)** may override other conditions in specific cases.  

This skill balances observed patterns and resolves most cases, though edge scenarios remain ambiguous.