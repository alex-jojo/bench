---
name: HT-ht05-h12
description: |
  **Skill:** When the lead guest's route is a high-speed train (condition b is true), the required hotel is **Yunbo Hotel**.
---

**Skill:** When the lead guest's route is a high-speed train (condition b is true), the required hotel is **Yunbo Hotel**.  

**Observations:**  
- The trip's route is a high-speed train (b = true), which satisfies condition b.  
- The first true condition (b) determines the hotel, overriding other conditions (a, c, d, e, f).  
- The party has three travelers (f = true), but this is irrelevant here since condition b is already true.  

**Unresolved Alternatives:**  
- If condition b is false (e.g., a flight or coach), the hotel selection would depend on other conditions (e.g., arrival time, number of nights, or first visit).  
- The example confirms that **Yunbo Hotel** is selected when b is true, but other hotels (Songting, Hechuan, Qinglan) may apply under different conditions.  

**Instance-Specific Guidance:**  
- Prioritize condition b (train route) as it directly determines the hotel in this case.  
- If the arrival time is after 22:00 (d = true), or if the trip spans three nights (c = true), those conditions would override b.  

**Note:** This skill is based on the example provided and may not cover all edge cases. Further data is needed to confirm general rules.
