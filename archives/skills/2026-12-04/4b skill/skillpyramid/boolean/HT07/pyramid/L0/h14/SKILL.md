---
name: HT-ht07-h14
description: |
  **Skill:** When the intercity leg is a train (b = true) and the hotel arrival is at or after 22:00 on the check-in date (d = true), the required hotel is **Hechuan Hotel**.
---

**Skill:** When the intercity leg is a train (b = true) and the hotel arrival is at or after 22:00 on the check-in date (d = true), the required hotel is **Hechuan Hotel**.  

**Evidence:**  
- The input satisfies **b = true** (high-speed train) and **d = true** (arrival at 00:20, which is after 22:00).  
- The correct label "Hechuan Hotel" was submitted and confirmed.  

**Unresolved Alternatives:**  
- If the intercity leg is a train (b = true) but arrival is before 22:00 (d = false), the hotel might be **Yunbo Hotel** (untested).  
- If the trip covers three nights (c = true) and arrival is after 22:00 (d = true), the hotel could be **Qinglan Hotel** (untested).  

**Guidance:** Prioritize **b** and **d** combinations first, as they directly align with the example's correct outcome. Always verify arrival time and transport type against the cutoffs.
