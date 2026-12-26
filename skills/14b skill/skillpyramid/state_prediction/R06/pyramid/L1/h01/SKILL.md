---
name: state-prediction-r06-h01
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Rule:**  
- **K3 (BE):** [reuse skill: k3-be-relationship-edit | when: K3 pressed | provides: modify BE track based on B-E relationship state]  
- **K2 (CD):** When the relationship between C and D is *direct*, pressing K2 removes the CD track.  

**Observations from Trajectory H01:**  
- **Step 4:** Before state `["AD","BE","CD","CE","DE"]` (BE exists). Pressing K3 removes BE (direct → remove).  
- **Step 6:** Before state `["CD","CE","DE"]` (CD exists). Pressing K2 adds BC instead of removing CD (conflict with rule).  

**Unresolved Cases:**  
- **K2 (CD):** Inconsistent behavior. When CD is direct (step 6), it adds BC instead of removing CD. When CD is disconnected (step 2), it adds DE instead of adding CD.  
- **K1 (AB):** No consistent rule inferred. Pressing K1 when AB is disconnected (step 3) adds CD, not AB.  

**Conclusion:**  
The rule for **K3 (BE)** is confirmed (delegated to reusable skill). **K2 (CD)** and **K1 (AB)** require further data to resolve ambiguities.
