---
name: state-prediction-tk02-h07
description: |
  **Skill:**
---

**Skill:**  
- **V1 (A-B):**  
  - If A = B (EQUAL), increase A by 1 and decrease D by 1 (observed in H07 step 1).  
  - If A > B (HIGH), decrease A and C by 1 each (observed in H07 step 2).  
- **V2 (B-C):**  
  - If B > C (HIGH), decrease A and B by 1 each (observed in H07 steps 3–5).  
- **V3 (C-D):**  
  - If C < D (LOW), decrease A and C by 1 each (observed in H07 step 6).  

**Unresolved Cases:**  
- V1’s effect when A < B (LOW) is untested.  
- V2’s effect when B ≤ C (EQUAL/LOW) is untested.  
- V3’s effect when C ≥ D (EQUAL/HIGH) is untested.  

**Evidence:**  
- Trajectory H07 confirms the above rules for observed comparisons.  
- No contradictions in the trajectory.  
- Other cases remain unverified.
