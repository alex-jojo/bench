---
name: HT-ht07-h08
description: |
  **Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the required hotel is **Songting Hotel**.
---

**Skill:** If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the required hotel is **Songting Hotel**.  

**Observations:**  
- The example input satisfies **a** (meeting at 08:30, before 09:00) and **c** (three nights), but **a** is evaluated first and is true, leading to the correct label **Songting Hotel**.  
- **b** (train arrival) is false (flight used), **d** (arrival at 22:30) is true, **e** (first visit) is false, and **f** (at least two people) is true. However, the first true condition (**a**) determines the hotel.  

**Unresolved Alternatives:**  
- If **a** is false, the next condition (e.g., **c** or **d**) might apply, but the example does not test this.  
- The mapping of other conditions (e.g., **c**, **d**, or **f**) to hotels is untested.  

**Instance-Specific Guidance:**  
- Prioritize **a** first; if true, select **Songting Hotel**.  
- If **a** is false, evaluate **c**, **d**, or **f** in order, but the exact hotel selection for these conditions is not determined by this example.
