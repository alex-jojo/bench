

**Skill:**  
If the first true condition is **a** (meeting before 09:00):  
- **Flight arrival** and **first-time visit** → **Songting Hotel**.  
- **Flight arrival** and **not first-time** → **Hechuan Hotel**.  
- **Train arrival** → **Hechuan Hotel**.  

If the first true condition is **b** (train arrival):  
- **First-time visit** and **arrival after 22:00** → **Qinglan Hotel**.  
- Else → **Songting Hotel**.  

**Instance-Specific Guidance:**  
- For **a**-true cases: Prioritize **Songting** for first-time flight arrivals, **Hechuan** for non-first-time or train arrivals.  
- For **b**-true cases: Use **Qinglan** only for first-time visits with post-22:00 arrivals; otherwise, default to **Songting**.  

**Unresolved Alternatives:**  
- Conflicts arise when **b**-true cases involve non-first-time visits with post-22:00 arrivals (e.g., H03). Future examples may clarify whether **Songting** or **Hechuan** is correct in such scenarios.