---
name: state-prediction-r10-h14
description: |
  Provisional Skill for Instance H14
---

### Provisional Skill for Instance H14

**Supported Rules:**

1. **K2 (CD):**
   - **Direct (CD present)** → **Remove CD** (Observed in step 1).
   - **Indirect (C-D connected via E)** → **Remove DE** (Observed in step 2).
   - **Disconnected (C-D not connected)** → **Add BC** (Observed in step 4).

2. **K3 (BE):**
   - **Indirect (B-E connected via C)** → **Add BE** (Observed in step 5).
   - **Direct (BE present)** → **Add AC** (Observed in step 6).
   - **Disconnected (B-E not connected)** → **Remove AD** (Observed in step 3).

**Applicability:**  
These rules are derived from the trajectory H14, where each button press corresponds to a specific edit based on the pre-press relationship of the inspection pair. For example, pressing **K2** when **CD** is indirect (connected via E) removes **DE**, and pressing **K3** when **BE** is disconnected removes **AD**.

**Unresolved Cases:**  
The rules are specific to the observed states in H14. Other scenarios (e.g., pressing K2 when CD is disconnected and targeting a different track than BC) are untested and remain possibilities. The same button may have different effects in different states, as per the problem statement.

**Evidence:**  
- Trajectory H14 confirms these edits for the listed relationships.  
- No conflicting observations are present in this trajectory.  

**Note:** These rules are provisional and apply only to the observed conditions in H14. Further testing is required to generalize beyond this instance.
