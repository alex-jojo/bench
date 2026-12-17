

```markdown
**Skill: Prioritize Meeting Time and Stay Duration Over Arrival Method**

**Guidance:**  
- **Choose "Hechuan Hotel"** if:  
  - The first meeting starts **strictly before 09:00** (condition `a = true`).  
  - The stay is **three consecutive nights** (condition `c = true`).  
- **Choose "Yunbo Hotel"** if:  
  - The lead guest arrives by **train** (condition `b = true`) **and** the first meeting starts **at or after 09:00** (condition `a = false`).  
  - The arrival time is **at or after 22:00** on the check-in date (condition `d = true`).  
- **Default to "Hechuan Hotel"** if none of the above conditions apply, but prioritize `c` (three nights) over `d` (arrival time) when both are true.  

**Unresolved Alternatives:**  
- Ambiguity in cases where `b = true` and `d = true` (e.g., H09) may require further differentiation based on additional factors (e.g., number of travelers, previous visits).  
- Cases with `d = true` and `a = false` (e.g., H07) consistently favor "Yunbo Hotel," but exceptions like H16 (train, `d = true`, `a = false`) also select "Yunbo Hotel."  
```