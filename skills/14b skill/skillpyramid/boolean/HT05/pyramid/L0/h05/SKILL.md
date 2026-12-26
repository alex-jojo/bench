---
name: HT-ht05-h05
description: |
  **Provisional Skill for Instance H05**
---

**Provisional Skill for Instance H05**  
If the lead guest arrives via train (b) and the stay includes three consecutive nights (c), select **Hechuan Hotel**. This aligns with the trajectory where both conditions were true, and the submission was confirmed correct.  

**Key Observations:**  
- **b (train arrival)** and **c (3+ nights)** were true in this case, triggering the first condition.  
- **e (first visit)** and **f (≥2 travelers)** are unused here but may map to other conditions (e.g., Yunbo Hotel).  
- **d (arrival ≥22:00)** and **a (pre-09:00 meeting)** were false, ruling out Qinglan Hotel and defaulting to Hechuan via the first valid condition.  

**Unresolved Alternatives:**  
- The exact mapping of other conditions (e.g., e/f to Yunbo, d/a to Qinglan) remains untested in this trajectory.  
- The default (Songting Hotel) is only used if all three conditions are false.  

**Instance-Specific Guidance:**  
Prioritize **b AND c** for Hechuan Hotel when applicable. Verify other conditions (e/f, d/a) only if the first condition is false.
