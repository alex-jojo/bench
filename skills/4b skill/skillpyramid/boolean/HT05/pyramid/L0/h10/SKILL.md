---
name: HT-ht05-h10
description: |
  **Skill Extracted:**
---

**Skill Extracted:**  
When the booking covers at least three consecutive nights (**c = true**) and the lead guest arrives at or after 22:00 (**d = true**), the hotel selection is influenced by the lead guest's solo travel (**f = false**) and prior visit (**e = false**). The correct hotel is not Qinglan Hotel in this scenario, suggesting that the "Songting Hotel" or "Hechuan Hotel" may be preferred under these conditions.  

**Unresolved Alternatives:**  
- The mapping of condition **c** (three nights) to hotel choices remains ambiguous without explicit rules.  
- The default option (not triggered here) might depend on factors like **d**, **e**, and **f**, but this is untested.  

**Instance-Specific Guidance:**  
- Prioritize hotels that accommodate solo travelers and align with arrival timing (**d = true**).  
- Avoid Qinglan Hotel in cases where **c = true** and **f = false**.  

**Label:** Songting Hotel (provisional, based on inferred prioritization of solo travel and arrival timing).
