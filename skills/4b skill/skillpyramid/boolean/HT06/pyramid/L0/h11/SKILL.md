---
name: HT-ht06-h11
description: |
  **Skill:** When the lead guest's final intercity leg is a train (condition b is true), the required hotel is **Yunbo Hotel**.
---

**Skill:** When the lead guest's final intercity leg is a train (condition b is true), the required hotel is **Yunbo Hotel**.  

**Established:**  
- The lead guest's final intercity leg is a high-speed train (b = true), triggering condition b.  
- The first true condition (b) determines the hotel selection, leading to **Yunbo Hotel**.  

**Unresolved Alternatives:**  
- If condition c (three consecutive nights) is true and b is false, the hotel might differ (e.g., Hechuan Hotel).  
- If the arrival time is after 22:00 (d = true) and b is false, the hotel could vary (e.g., Qinglan Hotel).  

**Supporting Trajectory ID:** H11.  

**Guidance:** Prioritize condition b (train travel) over others when true. If unresolved, default to the hotel associated with d (arrival after 22:00) or other conditions.
