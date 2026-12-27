---
name: HT-ht10-h08
description: |
  **Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the contract hotel is **Qinglan Hotel**.
---

**Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the contract hotel is **Qinglan Hotel**.  

**Evidence:**  
- The lead guest’s first meeting is at 08:30 (before 09:00), satisfying **a**.  
- The stay is for two nights (fails **c**), arrival is at 20:30 (fails **d**), and the lead guest’s intercity leg is a flight (fails **b**).  
- **e** (first visit) and **f** (multiple travelers) are true but are not the first valid condition.  

**Unresolved Alternatives:**  
- If **d** (arrival at or after 22:00) were true, the hotel might differ.  
- If **b** (train arrival) were true, **Yunbo Hotel** could be selected.  

**Instance-Specific Guidance:**  
Prioritize **a** when the meeting time is before 09:00. If **d** or **b** apply, re-evaluate.
