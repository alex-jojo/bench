---
name: state-prediction-tk02-h17
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory H17, the following rules are supported for valve effects:

- **V2 (B/C comparison):**  
  When **B < C (LOW)**:  
  - A: -1, B: +1, C: 0, D: +1.  
  (Observed in steps 2 and 3.)

- **V3 (C/D comparison):**  
  When **C = D (EQUAL)**:  
  - A: -1, B: -1, C: +1, D: 0.  
  (Observed in step 1.)  
  When **C < D (LOW)**:  
  - A: -1, B: 0, C: -1, D: 0.  
  (Observed in steps 4 and 5.)

**Untested Possibilities:**  
- For **V2**, when **B > C (HIGH)** or **B = C (EQUAL)**, the changes are unknown.  
- For **V3**, when **C > D (HIGH)**, the changes are unobserved.  
- **V1** (A/B comparison) has no recorded data, so its behavior is unresolved.  

**Notes:**  
- The trajectory’s final state [3,4,5,8] does not match the goal [5,2,10,7], but individual valve steps are valid based on observed comparisons.  
- No general rules (e.g., "always -1 for A when V3 is opened") are confirmed due to limited data.  

**Cited Trajectory:** H17 (steps 1–5).
