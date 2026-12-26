---
name: state-prediction-tk10-h02
description: |
  Skill: Valve Action Effects from Trajectory H02
---

### Skill: Valve Action Effects from Trajectory H02

**Supported Rules:**
- **V1 (A-B):**  
  - **EQUAL (A=B):** B increases by +1 (observed in step 1).  
  - **LOW (A < B):** B decreases by -1, D increases by +1 (observed in step 2).  

- **V3 (C-D):**  
  - **LOW (C < D):** D decreases by -1 (observed in step 4).  
  - **EQUAL (C=D):** A and B increase by +1, D decreases by -1 (observed in step 5).  

- **V2 (B-C):**  
  - **HIGH (B > C):** B and D decrease by -1 (observed in step 6).  

**Unresolved Cases:**  
- V1's **HIGH (A > B)** case, V2's **EQUAL/LOW (B=C or B < C)**, and V3's **HIGH (C > D)** scenarios remain untested in this trajectory.  

**Observations from H02:**  
- V1's actions align with EQUAL/LOW cases.  
- V3's EQUAL case involves unexpected changes to A/B, suggesting non-local effects.  
- V2's HIGH case reduces B and D, consistent with the goal state.  

**Note:** This trajectory confirms specific valve behavior but does not rule out alternative explanations for untested cases.
