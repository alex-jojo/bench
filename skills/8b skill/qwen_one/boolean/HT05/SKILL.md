

```markdown
## Skill: Hotel Selection Based on Trip Conditions

**Guidance:**  
Use the following priority rules to select the contract hotel:  
1. **If the first meeting starts strictly before 09:00 (a = true)** → **Qinglan Hotel**.  
2. **If the lead guest arrives by train (b = true)** → **Yunbo Hotel**.  
3. **If the booking covers at least three consecutive nights (c = true)** → **Hechuan Hotel**.  
4. **Default (if all above are false)** → **Songting Hotel**.  

**Unresolved Alternatives:**  
- Cases where multiple conditions are true (e.g., a and c) may require re-evaluation of priority.  
- Ambiguity in the default rule when arrival times (d) or other factors (e, f) are critical but not explicitly mapped.  
``` 

**Supporting Trajectories:**  
- H02 (a = true → Qinglan) ✅  
- H04 (b = true → Yunbo) ✅  
- H05 (c = true → Hechuan) ✅  
- H16 (default → Yunbo) ❌ (conflict with rule 4).  
- H19 (c = true → Hechuan) ✅  

**Note:** The skill prioritizes a, b, and c in that order, but exceptions exist (e.g., H16), requiring further refinement.