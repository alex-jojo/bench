---
name: HT-ht10-h02
description: |
  **Skill:**
---

**Skill:**  
When a meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the lead guest's first visit (e is true), and the arrival is at or after 22:00 (condition d is true), the **Songting Hotel** is selected. This is confirmed by the example where the meeting at 08:30, first visit, and 22:30 arrival triggered condition a, leading to the correct label.  

**Unresolved Alternatives:**  
- If the meeting starts at 08:59 (condition a false), the hotel selection may depend on condition d (arrival time) or e (first visit).  
- If the stay is for three nights (condition c true), the hotel could vary based on other factors not specified in the example.  

**Instance-Specific Guidance:**  
- Prioritize condition a (meeting timing) if true, as it overrides other conditions.  
- For arrivals after 22:00 (condition d true), Songting Hotel is valid, but this depends on other conditions.  
- Ensure the lead guest's status (e.g., solo travel) aligns with condition f (at least two people), which may invalidate certain options.
