---
name: state-prediction-tk01-h19
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H19:**

1. **V2 (B-C Valve):**  
   - When **B is LOW** compared to C (B < C):  
     - **B decreases by 1**, **C increases by 1**.  
     - **D may decrease by 1** (unconfirmed pattern in step 4).  
   - *Untested:* Effects when B is HIGH or EQUAL to C.

2. **V3 (C-D Valve):**  
   - When **C is HIGH** compared to D (C > D):  
     - **C increases by 1**, **A increases by 1**.  
   - *Untested:* Effects when C is LOW or EQUAL to D.

3. **V1 (A-B Valve):**  
   - When **A is HIGH** compared to B (A > B):  
     - **A increases by 1**, **C increases by 1**.  
   - *Untested:* Effects when A is LOW or EQUAL to B.

**Limitations & Unresolved Cases:**  
- The observed patterns involve **non-local changes** (e.g., V3 affecting A, V1 affecting C), which are not directly tied to the valve’s assigned tanks. These may be coincidental or part of a broader rule not tested here.  
- **No evidence** for valve behavior in other comparison cases (e.g., V2 when B = C or B > C).  
- **Unconfirmed** whether D’s changes (e.g., step 4) are systematic or anomalies.  

**Trajectory Evidence:**  
- Steps 2, 4 (V2: B LOW → B-1, C+1).  
- Steps 3, 6 (V3: C HIGH → A+1, C+1).  
- Steps 5, 7 (V1: A HIGH → A+1, C+1).  

**Conclusion:**  
These rules apply **only to the observed conditions** in H19. Further testing is required to confirm or refute their generality.
