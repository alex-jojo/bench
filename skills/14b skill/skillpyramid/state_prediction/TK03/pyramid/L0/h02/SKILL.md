---
name: state-prediction-tk03-h02
description: |
  Skill: Valve Action and Level Change Rules from Trajectory H02
---

### Skill: Valve Action and Level Change Rules from Trajectory H02

**Observed Rules:**
- **V1 (A-B)**:
  - **EQUAL (A = B)**: Increases A by 1, decreases B by 1.  
    *Evidence: Step 4 of H02: [5,3,4,4] after V1 opens when A=4, B=4.*
  - **HIGH (A > B)**: Increases A by 1, leaves B unchanged.  
    *Evidence: Step 6 of H02: [5,2,5,4] after V1 opens when A=4, B=2.*

- **V2 (B-C)**:
  - **LOW (B < C)**: Decreases B by 1, increases C by 1.  
    *Evidence: Step 5 of H02: [4,2,5,4] after V2 opens when B=3, C=4.*

- **V3 (C-D)**:
  - **HIGH (C > D)**: Decreases C by 1, leaves D unchanged.  
    *Evidence: Steps 1–3 of H02: C decreases from 8 → 7 → 6 → 5 while D remains 4.*

**Unresolved Cases:**
- **V1 (A-B)**: No evidence for **LOW (A < B)**. Could involve other changes (e.g., B increases, A unchanged).
- **V2 (B-C)**: No evidence for **HIGH (B > C)** or **EQUAL (B = C)**. Possible alternate rules exist.
- **V3 (C-D)**: No evidence for **EQUAL (C = D)** or **LOW (C < D)**. Behavior in these cases is unknown.

**Applicability:**  
These rules apply only to the observed comparison cases in H02. Future tasks should verify assumptions about untested scenarios (e.g., V1 in LOW, V2 in HIGH, V3 in EQUAL/LOW).
