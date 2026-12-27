

### Skill: Hotel Selection Based on Traveler Conditions

**Rule:**  
Evaluate the following conditions in order:  
1. **a (Meeting before 09:00 on the day after check-in):** If true, select **Songting Hotel**.  
2. **b (Train arrival):** If true, select **Hechuan Hotel**.  
3. **d (Arrival at or after 22:00 on check-in date):** If true, select **Qinglan Hotel**.  
4. **Default:** Select **Yunbo Hotel**.  

**Explanation:**  
- **a** prioritizes meetings starting before 09:00, aligning with early check-in flexibility.  
- **b** favors train travel, which is explicitly tied to the "train" condition in the task.  
- **d** ensures arrival after 22:00, which is a key cutoff for hotel availability.  
- **Default** applies when none of the above conditions are met, typically for cases with no train travel, late arrivals, or non-first-time visits.  

**Unresolved Alternatives:**  
- Conflicts arise when **a** and **b** are both true (e.g., H02), but the correct answer is **Songting**.  
- Cases with **b** and **d** true (e.g., H11) may require further clarification on priority between train arrival and late arrival.  

**Instance-Specific Guidance:**  
- Prioritize **a** over **b** in cases where both are true (e.g., first-time travelers arriving by train).  
- Use **d** only when arrival is explicitly after 22:00, as in H10 and H11.