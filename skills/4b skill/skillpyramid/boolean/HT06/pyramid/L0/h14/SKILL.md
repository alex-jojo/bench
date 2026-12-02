---
name: HT-ht06-h14
description: |
  **Skill Induction:**
---

**Skill Induction:**  
In the given example, the lead guest's trip meets condition **c** ("The booking covers at least three consecutive nights") and is the first true condition evaluated. The correct hotel selected was **Hechuan Hotel**, indicating that **condition c maps to Hechuan Hotel**. However, the mapping of other conditions (e.g., condition d or condition b) remains untested due to limited data.  

**Key Observations:**  
- **Condition c** (three consecutive nights) was the first true condition, leading to the selection of **Hechuan Hotel**.  
- **Condition e** (first visit) and **condition f** (at least two people) were not directly used in the decision, as the trip had only one guest.  
- **Condition d** (arrival time) was false (19:30 arrival), but it was not the first true condition.  

**Unresolved Alternatives:**  
- The mapping of **condition d** (arrival time ≥ 22:00) to a hotel is unknown.  
- The role of **condition b** (train vs. flight) in hotel selection is unclear without further examples.  

**Instance-Specific Guidance:**  
If **condition c** is true (three nights), prioritize **Hechuan Hotel**. For other conditions (e.g., condition d or b), further examples are needed to determine their hotel mappings.  

**Markdown Skill:**  
If the booking covers at least three consecutive nights (**c = true**), select **Hechuan Hotel**. Otherwise, evaluate subsequent conditions or defaults.
