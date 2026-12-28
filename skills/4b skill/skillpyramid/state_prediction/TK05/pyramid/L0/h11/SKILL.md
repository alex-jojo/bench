---
name: state-prediction-tk05-h11
description: |
  The supported rules derived from trajectory **H11** are as follows:
---

The supported rules derived from trajectory **H11** are as follows:

- **V1 (A, B)**:  
  - **HIGH** (A > B): Delta `[-1, +1, 0, +1]` (step 3: A→8, B→8, D→11).  

- **V2 (B, C)**:  
  - **EQUAL** (B = C): Delta `[-1, 0, +1, -1]` (step 0: A→8, C→8, D→9).  
  - **LOW** (B < C): Delta `[+1, 0, +1, 0]` (step 1: A→9, C→9).  

- **V3 (C, D)**:  
  - **EQUAL** (C = D): Delta `[0, 0, 0, +1]` (step 2: D→10).  

**Unresolved Cases**:  
- **V1** (EQUAL, LOW): No evidence.  
- **V2** (HIGH): No evidence.  
- **V3** (LOW, HIGH): No evidence.  

These unresolved cases cannot be determined from the provided trajectory, as the rules for these scenarios are not tested. The observed rules apply only to the specific comparison cases covered by the trajectory.
