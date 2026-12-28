---
name: state-prediction-tk05-h05
description: |
  The supported rules derived from trajectory H05 are as follows:
---

The supported rules derived from trajectory H05 are as follows:

- **V1 (A/B comparison):**  
  - **HIGH (A > B):** Delta vector `[-1, +1, 0, +1]` (A-1, B+1, C0, D+1).  
    *Example: Step 1 (before [5,2,2,10] → after [4,3,2,11]).*

- **V3 (C/D comparison):**  
  - **LOW (C < D):** Delta vector `[0, -1, +1, +1]` (A0, B-1, C+1, D+1).  
    *Example: Step 2 (before [4,3,2,11] → after [4,2,3,12]).*

- **V2 (B/C comparison):**  
  - **LOW (B < C):** Delta vector `[+1, 0, +1, 0]` (A+1, B0, C+1, D0).  
    *Example: Step 4 (before [4,1,4,13] → after [5,1,5,13]).*

**Unresolved Cases:**  
Other comparison cases (EQUAL, HIGH for V3, etc.) are not observed in the trajectory and cannot be determined. The rules for these scenarios remain untested and are not supported by the provided evidence.
