

```markdown
## Skill: Hotel Selection Based on Arrival Time and Travel Mode

**Guidance:**  
Prioritize conditions in the order of `a` (meeting before 09:00), `b` (train arrival), `c` (3+ nights), and `d` (arrival after 22:00). Use `e` (first visit) and `f` (group size) as tiebreakers. 

**Rules:**  
1. **If `a` is true** (meeting before 09:00):  
   - **Hechuan Hotel** (e.g., H01, H09).  
2. **Else if `b` is true** (train arrival):  
   - **Yunbo Hotel** (e.g., H09, H12).  
3. **Else if `c` is true** (3+ nights):  
   - **Qinglan Hotel** (e.g., H07, H08, H11).  
4. **Else if `d` is true** (arrival after 22:00):  
   - **Songting Hotel** (e.g., H02, H20).  
5. **Default (fallback):**  
   - **Songting Hotel** (e.g., H04, H16).  

**Unresolved Alternatives:**  
- Ambiguity in `d` (arrival after 22:00) when `c` is also true (e.g., H01 vs. H02).  
- Overlap between `b` and `e` (train + first visit) may require deeper context.  
```