---
name: state-prediction-r09-h11
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Rules Derived from Trajectory H11:**

1. **K1 (AB):**
   - **Disconnection (A-B disconnected):** Remove a track connected to A (e.g., AE in H11).
   - **Indirect connection (A-B via D):** Add AB (observed in step 4 of H11).

2. **K2 (CD):**
   - **Direct connection (CD present):** Remove CD (observed in step 2 of H11).
   - **Disconnection (C-D disconnected):** Add BD (observed in step 3 of H11).

3. **K3 (BE):**
   - **Indirect connection (B-E via D):** Remove AD (observed in step 5 of H11).

**Applicability:**
- These rules apply to the observed states in H11. For example, pressing K1 when AB is disconnected removes a track connected to A (AE), while pressing K2 when CD is disconnected adds BD. However, these edits are not always on the inspection pair’s track (e.g., K1’s edit in step 1 removes AE, not AB).

**Unresolved Cases:**
- The target track for edits (e.g., AE, BD, AD) is not explicitly tied to the inspection pair’s stations. This suggests the rule may depend on other factors (e.g., arbitrary track selection, or context from the current map state).
- No evidence exists for K3’s behavior in other relationships (direct or disconnected), or for K1/K2 in other states (e.g., K1 with direct AB).

**Caveats:**
- A single example (H11) cannot confirm these rules are universal. Alternative explanations (e.g., different target tracks in other states) remain possible.
