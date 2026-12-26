---
name: HT-ht05-h12
description: |
  Provisional Skill for Hotel Selection
---

### Provisional Skill for Hotel Selection

**Rule:**  
If the lead guest's first meeting starts before 09:00 on the morning after check-in **AND** their final intercity leg is a train, select **Qinglan Hotel**.  
Otherwise, if the booking covers at least three consecutive nights **OR** the arrival is at or after 22:00 on the check-in date, select **Hechuan Hotel**.  
Otherwise, if the lead guest is visiting the city for the first time **AND** the trip includes at least two people, select **Songting Hotel**.  
Otherwise, default to **Yunbo Hotel**.

**Evidence from H12:**  
- The lead guest's final intercity leg is a **train** (b = true), and the trip has **3 travelers** (f = true).  
- Since **b AND f** is true, the first condition (Qinglan Hotel) would apply. However, the correct answer was **Yunbo Hotel**, indicating this rule may not be fully accurate.  
- Re-evaluation shows **all three conditions** (a, c, d) are false in H12, and **e** is false, but **b** and **f** are true. This suggests the conditions might prioritize **b AND f** as a separate rule, but the example's correct answer (Yunbo) implies the **default** applies when no conditions are met.  

**Unresolved Alternative:**  
The example's correct answer (Yunbo) could indicate that **b AND f** is not a condition, and the default applies when **a, c, d, e** are all false. This requires further validation to confirm whether **b AND f** is part of a condition or part of the default logic.  

**Instance-Specific Guidance:**  
- Use the default (Yunbo Hotel) when **a, c, d, e** are false and **b** or **f** are true.  
- Verify if **b AND f** triggers a specific condition or is part of the default logic.
