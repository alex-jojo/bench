

```markdown
## Skill: Hotel Selection Based on Meeting Time, Arrival Method, and Stay Duration

**Guidance:**  
Prioritize conditions in the order of **a (meeting before 09:00)**, **d (arrival after 22:00)**, **b (train arrival)**, and default to **Hechuan Hotel** if none apply.  

**Unresolved Alternatives:**  
- Conflicts arise when multiple conditions overlap (e.g., meeting before 09:00 and arrival after 22:00).  
- Exceptions exist for stays of 3 nights (c) or first visits (e), which may override default logic.  

**Rule Mapping:**  
1. **If `a` is true (meeting before 09:00):** Select **Songting Hotel**.  
2. **Else if `d` is true (arrival after 22:00):** Select **Qinglan Hotel**.  
3. **Else if `b` is true (train arrival):** Select **Yunbo Hotel**.  
4. **Default:** Select **Hechuan Hotel**.  

**Supporting Trajectories:**  
- H01, H02, H05, H11 (a → Songting).  
- H01, H04, H12, H19 (d → Qinglan).  
- H07, H12, H17 (b → Yunbo).  
- H18, H20 (default → Hechuan).  
```