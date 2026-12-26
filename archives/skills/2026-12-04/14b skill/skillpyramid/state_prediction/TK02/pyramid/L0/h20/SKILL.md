---
name: state-prediction-tk02-h20
description: |
  Provisional Skill for Valve Actions (Trajectory H20)
---

### Provisional Skill for Valve Actions (Trajectory H20)

**Supported Rules:**
- **V1 (A-B comparison):**
  - **EQUAL (A = B):** Increases A by 1, decreases D by 1 (observed in step 1).
  - **HIGH (A > B):** Decreases D by 1 (observed in step 3).
- **V2 (B-C comparison):**
  - **HIGH (B > C):** Decreases A by 1 (observed in steps 2, 4–8).

**Unresolved Cases:**
- **V1 (A-B comparison):** No observations for **LOW (A < B)**.
- **V2 (B-C comparison):** No observations for **EQUAL (B = C)** or **LOW (B < C)**.
- **V3 (C-D comparison):** No observations for any comparison case.

**Applicability:**  
The rules above apply to the observed conditions in trajectory H20. Other scenarios (e.g., V1 with A < B, V2 with B = C) remain untested and are not ruled out by this data.
