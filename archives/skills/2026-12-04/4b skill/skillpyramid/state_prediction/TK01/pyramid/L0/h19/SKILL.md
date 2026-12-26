---
name: state-prediction-tk01-h19
description: |
  **Skill Output:**
---

**Skill Output:**  
The following rules are supported by the observed trajectory:  

- **V1 (A-B):**  
  - If **A > B** (HIGH), then **A +1**, **B 0**.  

- **V2 (B-C):**  
  - If **B = C** (EQUAL), then **B 0**, **C +1**.  
  - If **B < C** (LOW), then **B -1**, **C +1**.  

- **V3 (C-D):**  
  - If **C > D** (HIGH), then **C +1**, **D 0**.  

**Unresolved Cases:**  
- **V2 (B-C):** If **B > C** (HIGH), the effect is unknown.  
- **V1 (A-B):** If **A = B** (EQUAL) or **A < B** (LOW), the effect is unknown.  
- **V3 (C-D):** If **C = D** (EQUAL) or **C < D** (LOW), the effect is unknown.  

**Evidence:**  
- Trajectory H19 confirms V1, V2, and V3 effects for specific comparison cases.  
- The failure to reach the goal ([13,6,14,6]) does not invalidate individual valve steps but highlights unresolved cases.  

**Notes:**  
- All changes apply simultaneously to the two tanks of the opened valve.  
- Negative tank levels are clamped to zero.  
- The trajectory does not cover all possible comparison scenarios, leaving some valve behaviors untested.
