---
name: state-prediction-tk01-h11
description: |
  Skill: Valve Action Rules from Trajectory H11
---

### Skill: Valve Action Rules from Trajectory H11

**Supported Rules (from observed comparisons and changes):**  
- **V1 (A-B):**  
  - *EQUAL (A = B)* → `[0, +1, 0, 0]` (e.g., step 2).  
  - *LOW (A < B)* → `[-1, +1, -1, 0]` (e.g., step 3).  

- **V2 (B-C):**  
  - *HIGH (B > C)* → `[0, +1, 0, +1]` (steps 4–5).  

- **V3 (C-D):**  
  - *EQUAL (C = D)* → `[0, 0, 0, +1]` (step 1).  
  - *LOW (C < D)* → `[-1, 0, -1, +1]` (step 6).  

**Unresolved Cases (not tested in this trajectory):**  
- V1 when **HIGH (A > B)**.  
- V2 when **EQUAL (B = C)** or **LOW (B < C)**.  
- V3 when **HIGH (C > D)**.  

**Observations from Trajectory H11:**  
- Each valve action applied the expected delta vector for its tested comparison case.  
- The goal `[1,6,0,7]` was not reached (reward = 0), but intermediate steps aligned with the inferred rules.  

**Note:** This skill applies only to the tested comparison cases in H11. Other scenarios (e.g., V2 on EQUAL/LOW or V3 on HIGH) require further evidence.
