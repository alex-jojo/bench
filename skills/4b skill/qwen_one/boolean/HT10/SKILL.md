

### Skill: Hotel Selection Based on Arrival Method, Stay Duration, and Arrival Time

**Rule:**  
The correct hotel is determined by evaluating the following conditions in order:  
1. **Train Arrival (b):** If the lead guest arrives by train (including high-speed or conventional), select **Yunbo Hotel**.  
2. **3+ Night Stay (c):** If the stay is 3 or more consecutive nights, select **Qinglan Hotel**.  
3. **Arrival After 22:00 (d):** If the hotel arrival is at or after 22:00 on the check-in date, select **Hechuan Hotel**.  
4. **Default:** If none of the above apply, select **Songting Hotel**.  

**Example:**  
- **H01:** Train arrival (b is true) → **Yunbo Hotel**.  
- **H02:** Flight arrival (b is false), 2-night stay (c is false), arrival at 22:30 (d is true) → **Hechuan Hotel** (but feedback says correct is Songting, indicating exceptions).  
- **H09:** Train arrival (b is true) → **Yunbo Hotel**.  
- **H07:** 3-night stay (c is true) → **Qinglan Hotel**.  

**Unresolved Alternative:**  
If the lead guest is visiting for the first time (e is true) and the meeting is before 09:00 (a is true), the default (Songting) may override other conditions in some cases.  

**Instance-Specific Guidance:**  
- Prioritize **train arrival (b)** over other conditions.  
- If **3+ nights (c)** and **arrival after 22:00 (d)** both apply, **Hechuan Hotel** is preferred.  
- For **flight arrivals (b is false)** and **first-time visits (e is true)**, **Songting Hotel** is the default unless other conditions override.  

**Note:** Some cases (e.g., H02) may require further refinement to align with feedback.