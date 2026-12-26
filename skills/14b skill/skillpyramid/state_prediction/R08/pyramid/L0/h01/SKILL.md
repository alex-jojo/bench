---
name: state-prediction-r08-h01
description: |
  Skill for Trajectory H01
---

### Skill for Trajectory H01

**Supported Rules:**

1. **K1 (AB):**
   - **Direct:** Removes track **AE** (observed in step 7).
   - **Indirect:** Adds direct track **AB** (observed in step 5).
   - **Disconnected:** Adds track **CE** (observed in step 2).

2. **K2 (CD):**
   - **Direct:** Adds track **AC** (observed in step 8).
   - **Indirect:** Removes track **BC** (observed in step 3).
   - **Disconnected:** Adds track **DE** (observed in step 4).

3. **K3 (BE):**
   - **Direct:** Removes track **BE** (observed in step 1).
   - **Indirect:** Adds track **CD** (observed in step 6).

**Applicability:**
- These rules apply based on the **pre-press relationship** of the inspection pair (direct, indirect, disconnected).
- Each button's effect is consistent for the same relationship across the trajectory (e.g., K1 always adds CE when AB is disconnected, as in step 2).

**Unresolved Cases:**
- **K3 (BE):** No observation for when BE is disconnected (no path exists). The effect in this case is untested.
- **K1 (AB):** If AB is direct and the button is pressed again (e.g., after step 7), the effect (removing AE) is not confirmed to be repeatable in other states.

**Evidence:**
- Rules derived from trajectory **H01**, steps 1–8. All tested cases align with the observed edits. Unresolved cases are not covered by the provided data.
