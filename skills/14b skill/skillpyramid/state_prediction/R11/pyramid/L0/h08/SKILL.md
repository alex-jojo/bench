---
name: state-prediction-r11-h08
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Rules:**
1. **K3 (BE):**
   - **Indirect (B-E connected via path):** Removes a track connected to **E** (e.g., `CE` in trajectory H08, step 1).
   - **Disconnected (B-E not connected):** Adds a track connected to **E** (e.g., `AE` in trajectory H08, step 2).
   - **Direct (BE present):** Adds a track connected to **A** (e.g., `AC` in trajectory H08, step 8).

2. **K1 (AB):**
   - **Direct (AB present):** Removes `AB` (e.g., trajectory H08, step 3).
   - **Disconnected (A-B not connected):** Adds a track connecting **B** to a station **connected to A** (e.g., `BE` in trajectory H08, step 7).

3. **K2 (CD):**
   - **Direct (CD present):** Removes a track connected to **D** (e.g., `AD` in trajectory H08, step 4).
   - **Disconnected (C-D not connected):** Adds a track connected to **D** (e.g., `DE` in trajectory H08, step 6).

**Unresolved Cases:**
- The rule for **K2** when the relationship is disconnected (not observed in the given trajectory) remains untested.
- **K3**'s action when the relationship is direct (e.g., adding `AC` in step 8) may depend on other factors not fully captured by the inspection pair's relationship.

**Evidence:**
- Trajectory H08, steps 1–8 confirm the above patterns for K1, K2, and K3 under specific relationships (direct, indirect, disconnected).
- Failed reward (0) suggests the rules may not fully align with the goal, but individual steps are consistent with the derived rules.
