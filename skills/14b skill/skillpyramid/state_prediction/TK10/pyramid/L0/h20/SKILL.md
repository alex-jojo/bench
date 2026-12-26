---
name: state-prediction-tk10-h20
description: |
  Skill: Valve Action Effects Based on Observed Trajectory
---

### Skill: Valve Action Effects Based on Observed Trajectory

**Supported Rules:**

- **V1 (A-B valve)**:  
  - When **A > B (HIGH)**, the change vector is `[+1, 0, -1, +1]` (A increases, C decreases, D increases).  
  - *Observed in steps 2, 3, and 5 of trajectory H20.*

- **V2 (B-C valve)**:  
  - When **B == C (EQUAL)**, the change vector is `[0, -1, 0, +1]` (B decreases, D increases).  
  - When **B > C (HIGH)**, the change vector is `[+1, -1, 0, -1]` (A increases, B decreases, D decreases).  
  - *Observed in steps 1 and 7 of trajectory H20.*

- **V3 (C-D valve)**:  
  - When **C < D (LOW)**, the change vector is `[0, 0, 0, -1]` (D decreases).  
  - *Observed in steps 4 and 8 of trajectory H20.*

**Unresolved Cases:**

- **V1** has not been tested in **EQUAL** (A == B) or **LOW** (A < B) scenarios.  
- **V2** has not been tested in **LOW** (B < C) scenarios.  
- **V3** has not been tested in **EQUAL** (C == D) or **HIGH** (C > D) scenarios.  

**Evidence Context:**  
The trajectory H20 confirms the above rules for specific comparison cases. Other cases remain untested and cannot be ruled out based on this data alone. For example, V1's behavior in EQUAL/LOW or V2's behavior in LOW scenarios is unknown.  

**Application:**  
Use the supported rules for the observed cases. Avoid assuming behavior for untested cases.
