---
name: HT-ht06-h20
description: |
  **Skill:**
---

**Skill:**  
If the lead guest travels by train (condition b is true), the contract hotel is **Qinglan Hotel**.  

**Explanation:**  
In the provided instance, the lead guest took a high-speed train (b = true), making condition b the first true condition. This triggered the selection of Qinglan Hotel. The other conditions (a = false, c = false, d = true, e = false, f = false) were not evaluated because the first true condition (b) determined the outcome.  

**Unresolved Alternatives:**  
- If the lead guest arrives after 22:00 (d = true), does this override condition b?  
- Could the hotel selection depend on the number of nights (c) or other factors not explicitly tied to the conditions?  

**Instance-Specific Guidance:**  
Prioritize condition b (train travel) over other criteria when it is true. Qinglan Hotel is the default for train-based itineraries.
