

**Skill:**  
If the lead guest's final intercity leg is by train (b is true), then the hotel is **Songting Hotel**. This applies when the stay is at least three nights (c is true) or the arrival time is after 22:00 (d is true). For other cases, the hotel depends on the first visit (e is true) and meeting time (a is true).  

**Instance-Specific Guidance:**  
- **Train intercity leg (b is true)**: Use **Songting Hotel**.  
- **First visit (e is true)** and **meeting before 09:00 (a is true)**: Use **Hechuan Hotel**.  
- **Arrival after 22:00 (d is true)**: Use **Songting Hotel**.  
- **Default**: If none of the above, use **Yunbo Hotel**.  

**Unresolved Alternatives:**  
- When the intercity leg is by train but the stay is less than three nights, the hotel may vary (e.g., H04, H09).  
- Conflicts arise when arrival time is after 22:00 but the intercity leg is by train (e.g., H04, H08).  

**Example:**  
- H01 (train, first visit, arrival after 22:00) → **Songting Hotel**.  
- H04 (train, arrival after 22:00, stay <3 nights) → **Qinglan Hotel** (contradicts the rule, but feedback was correct).  
- H12 (train, arrival after 22:00, stay <3 nights) → **Songting Hotel** (correct).  

This skill prioritizes train intercity legs and arrival timing, but exceptions exist due to overlapping conditions.