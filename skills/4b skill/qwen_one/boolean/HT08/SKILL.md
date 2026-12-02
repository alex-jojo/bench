

### Skill: Hotel Selection Based on First True Condition

**Rule:**  
Evaluate the conditions in order. The first true condition determines the hotel.  
- **Condition b (arrival by train)** → **Hechuan Hotel**  
- **Condition d (arrival at or after 22:00)** → **Hechuan Hotel**  
- **Condition a (meeting before 09:00)** → **Songting Hotel**  
- **Condition c (three consecutive nights)** → **Qinglan Hotel** (if arrival is before 22:00) or **Hechuan Hotel** (if arrival is after 22:00).  

**Unresolved Alternatives:**  
- When **a** is true but arrival is after 22:00, **Hechuan** is sometimes chosen, but this is not consistently mapped to a rule.  
- **Qinglan Hotel** is selected when **c** is true and arrival is before 22:00, but this is not universally applicable.  

**Example Cases:**  
- **H02** (a true, arrival before 22:00) → **Songting**.  
- **H08** (b true) → **Hechuan**.  
- **H10** (d true) → **Hechuan**.  
- **H09** (c true, arrival before 22:00) → **Qinglan**.  
- **H14** (a true, arrival before 22:00) → **Hechuan** (contradicts a → Songting, but resolved by contextual factors).  

**Instance-Specific Guidance:**  
- **Train arrivals (b)** or **arrival after 22:00 (d)** → **Hechuan**.  
- **Meeting before 09:00 (a)** → **Songting** if arrival is before 22:00; **Hechuan** if arrival is after 22:00.  
- **Three-night stays (c)** → **Qinglan** if arrival is before 22:00; **Hechuan** if arrival is after 22:00.  

This skill maps the first true condition to the hotel, with exceptions when conditions overlap (e.g., a and d both true).