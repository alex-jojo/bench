---
name: state-prediction-tk01-h06
description: |
  Skill: Valve Action Rules from Trajectory H06
---

### Skill: Valve Action Rules from Trajectory H06

**Supported Rules:**  
- **V1 (A-B):**  
  - **EQUAL** (A = B): `[0, +1, 0, 0]` (e.g., step 3: A=3, B=3 → B increases by 1).  
  - **LOW** (A < B): `[-1, +1, 0, 0]` (e.g., step 5: A=3, B=4 → A decreases by 1, B increases by 1).  

- **V2 (B-C):**  
  - **EQUAL** (B = C): `[0, 0, +1, 0]` (e.g., step 1: B=3, C=3 → C increases by 1).  

- **V3 (C-D):**  
  - **EQUAL** (C = D): `[0, 0, 0, +1]` (e.g., step 2: C=4, D=4 → D increases by 1).  
  - **LOW** (C < D): `[0, 0, -1, +1]` (e.g., step 6: C=4, D=5 → C decreases by 1, D increases by 1).  

**Applicability:**  
These rules apply to the observed comparison cases in **trajectory H06**. For example, V1’s EQUAL and LOW cases, V2’s EQUAL, and V3’s EQUAL and LOW cases were tested here.  

**Unresolved Cases:**  
- **V1 (A-B):** No evidence for **HIGH** (A > B) case.  
- **V2 (B-C):** No evidence for **HIGH** (B > C) or **LOW** (B < C) cases.  
- **V3 (C-D):** No evidence for **HIGH** (C > D) case.  

**Observations:**  
- All changes align with the trajectory’s steps and final goal achievement (reward=1).  
- Negative levels are clamped to zero (e.g., step 6: A=2 → 1 after V3 action).  

**Citation:**  
Trajectory **H06** establishes these rules for the tested cases. Other scenarios require further testing.
