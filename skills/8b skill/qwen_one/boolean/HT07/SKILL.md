

```markdown
# Skill: Hotel Selection Based on Trip Conditions

**Guidance:**  
The correct hotel is determined by evaluating the first true condition from the ordered list of facts: **a (meeting after 09:00), b (intercity train arrival), c (three+ consecutive nights), d (arrival ≥22:00), e (first visit), f (multiple travelers)**. The mapping to hotels is as follows:  
- **a = Qinglan Hotel**  
- **b = Yunbo Hotel**  
- **c = Hechuan Hotel**  
- **d = Songting Hotel**  
- **e = Hechuan Hotel**  
- **f = Songting Hotel**  
If none are true, default to **Qinglan Hotel**.  

**Unresolved Alternatives:**  
- Conflicts arise when multiple conditions are true (e.g., **a** and **d**).  
- The priority order (a > b > c > d > e > f) may not align with all examples (e.g., H07, H19).  
```