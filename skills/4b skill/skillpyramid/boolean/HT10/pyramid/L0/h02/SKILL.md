---
name: HT-ht10-h02
description: |
  **Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the **Songting Hotel** is selected.
---

**Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the **Songting Hotel** is selected.  

**Evidence:**  
- The input met **a** (meeting at 08:30, before 09:00) and was correctly labeled as **Songting Hotel**.  
- **b** (train arrival) was false (flight), **c** (three nights) was false (two nights), **d** (arrival at 22:30) was true, **e** (first visit) was true, and **f** (multiple guests) was false.  

**Unresolved Alternatives:**  
- If **d** (arrival at 22:00 or later) is true, the hotel might differ, but **a** takes precedence.  
- **e** (first visit) and **d** (arrival time) could influence choices, but **a** is the first valid condition.  

**Guidance:** Prioritize **a** over other conditions. If **a** is true, **Songting Hotel** is the correct choice.
