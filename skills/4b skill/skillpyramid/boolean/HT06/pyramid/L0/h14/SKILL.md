---
name: HT-ht06-h14
description: |
  **Skill:**
---

**Skill:**  
If the booking covers at least three consecutive nights (condition c is true), the hotel is **Hechuan Hotel**. This is confirmed by the input where the stay is for three nights, and the feedback validates Hechuan as the correct choice.  

**Key Facts:**  
- **Condition c** is true (3-night stay).  
- **Condition a** (meeting before 09:00) and **condition b** (train arrival) are false.  
- **Default** (no conditions met) is not triggered.  

**Unresolved Alternative:**  
If the stay were fewer than three nights, the default hotel (Qinglan) might apply, but this case explicitly satisfies condition c.  

**Guidance:**  
Prioritize condition c when the stay meets the 3-night threshold. For flights (final leg), condition b is false, so it does not override other conditions.
