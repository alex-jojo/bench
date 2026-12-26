---
name: state-prediction-tk12-h05
description: |
  Skill: Valve Action Effects from Trajectory H05
---

### Skill: Valve Action Effects from Trajectory H05

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - When **A ≥ B** (HIGH or EQUAL), opening V1 decreases **A by 1** and leaves **B unchanged**.  
     - *Evidence:* Steps 3 and 4 of H05 (before: [5,4,4,4] → [4,4,5,3]; before: [4,4,5,3] → [3,4,5,3]).

2. **V3 (C-D Valve):**  
   - When **C = D** (EQUAL), opening V3 increases **C by 1** and leaves **D unchanged**.  
     - *Evidence:* Step 1 of H05 (before: [5,3,4,4] → [5,3,5,4]).  
   - When **C > D** (HIGH), opening V3 decreases **C by 1** and leaves **D unchanged**.  
     - *Evidence:* Step 2 of H05 (before: [5,3,5,4] → [5,4,4,4]).

**Unresolved Cases:**  
- **V1 (A-B Valve):** Effects for **A < B** (LOW) are untested.  
- **V3 (C-D Valve):** Effects for **C < D** (LOW) are untested.  
- **V2 (B-C Valve):** No observations in this trajectory.  

**Applicability:**  
These rules apply to the tested comparison cases in H05. Other scenarios require further testing.  

**Note:** A single trajectory does not establish universal rules (e.g., "V1 always decreases A when A ≥ B"). Alternative explanations (e.g., context-dependent changes) remain possible.
