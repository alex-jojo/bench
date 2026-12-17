

```markdown
# Skill: Hotel Selection Based on Trip Conditions

**Guidance:**  
When evaluating a trip itinerary, prioritize the following conditions in order:  
1. **a (Meeting before 09:00)**: If the first meeting on the day after check-in starts strictly before 09:00, select **Songting Hotel**.  
2. **b (Intercity train arrival)**: If the lead guest arrives by train (excluding coach or flight), select **Yunbo Hotel**.  
3. **d (Arrival after 22:00)**: If the hotel arrival is at or after 22:00 on the check-in date, select **Hechuan Hotel**.  
4. **e (First visit)**: If this is the lead guest’s first visit, select **Qinglan Hotel**.  

**Unresolved Alternatives:**  
- Cases where **a** and **d** are both true (e.g., arrival after 22:00 and meeting before 09:00) may still require further differentiation (e.g., number of travelers).  
- Conflicts arise when **a** is true but feedback indicates incorrect selection (e.g., H02). Additional factors like intercity transport type or traveler count might influence the outcome.  
- The role of **f (multiple travelers)** remains ambiguous, as some correct submissions involve groups while others are solo trips.  

**Example Mapping:**  
- **H01**: a (08:20) → Songting  
- **H03**: a (08:30) and e (first visit) → Songting  
- **H12**: a (08:30) and d (22:30) → Songting  
- **H09**: a (08:30) and e (first visit) → Hechuan (conflict resolved by default rule).  
```