---
name: state-prediction-tk05-h11
description: |
  Observed Valve Rules from Trajectory H11
---

### Observed Valve Rules from Trajectory H11

**Supported Rules:**
- **V2 (B-C):**  
  - **EQUAL (B=C):** Delta = `[-1, 0, +1, -1]` (Observed in step 1: `[9,7,7,10]` → `[8,7,8,9]`).  
  - **LOW (B < C):** Delta = `[+1, 0, +1, 0]` (Observed in step 2: `[8,7,8,9]` → `[9,7,9,9]`).  

- **V3 (C-D):**  
  - **EQUAL (C=D):** Delta = `[0, 0, 0, +1]` (Observed in step 3: `[9,7,9,9]` → `[9,7,9,10]`).  

- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[-1, +1, 0, +1]` (Observed in step 4: `[9,7,9,10]` → `[8,8,9,11]`).  

**Unresolved Cases:**  
- **V1 (A-B):** No data for **LOW (A < B)** or **EQUAL (A=B)**.  
- **V2 (B-C):** No data for **HIGH (B > C)**.  
- **V3 (C-D):** No data for **HIGH (C > D)** or **LOW (C < D)**.  

**Trajectory Evidence:**  
- Steps 1–4 confirm the above rules for tested cases.  
- The goal `[7,6,10,12]` was not reached, suggesting insufficient exploration of untested rules or alternative paths.  

**Conclusion:**  
Apply the observed deltas for tested valve-comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 with A < B). Further trials are needed to confirm or refute untested possibilities.
