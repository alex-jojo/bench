---
name: HT-ht05-h02
description: |
  **Skill for Instance H02**
---

**Skill for Instance H02**  
If the first meeting after check-in starts before 09:00 (condition **a** is true) **and** the lead guest is visiting the city for the first time (condition **e** is true), select **Qinglan Hotel**.  

**Observations from H02**:  
- **a** is true (meeting starts at 08:59), **d** is true (arrival at 22:00), and **e** is true (first visit).  
- The correct label was **Qinglan Hotel**, indicating that **a** likely takes precedence in the ordered conditions.  
- **Unconfirmed**: Whether **d** or **e** alone could also trigger Qinglan Hotel (no other submissions test this).  

**Future Guidance**: Prioritize **a** (early meeting time) when applicable. If **a** is false, evaluate **d** (late arrival) or **e** (first visit) in sequence. Default to other hotels only if all three conditions are false.
