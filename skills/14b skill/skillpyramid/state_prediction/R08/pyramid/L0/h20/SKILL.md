---
name: state-prediction-r08-h20
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observed Rules:**

- **K1 (AB):**
  - **If AB is disconnected:** Add **CE** (e.g., step 2 of trajectory H20).
  - **If AB is indirectly connected (via E-C-B):** Add **AB** (e.g., step 3 of H20).

- **K2 (CD):**
  - **If CD is disconnected:** Add **DE** (e.g., step 1 of H20).
  - **If CD is indirectly connected (via E):** Remove **CE** (e.g., step 4 of H20).

**Applicability:**
- These rules apply to the inspection pairs **AB** and **CD** based on their pre-press relationships (disconnected/indirect).
- The target track (e.g., CE, DE) is determined by the inspection pair's relationship and the current map state.

**Unresolved Cases:**
- **K3 (BE)** is not tested in this trajectory. No evidence exists for its behavior.
- No rule for **K1** when AB is **directly connected** (e.g., if AB already exists).
- No rule for **K2** when CD is **directly connected** (e.g., CD already exists).

**Evidence:**
- Trajectory H20 confirms the above rules for **K1** and **K2**.
- Failed reward (0) suggests the goal (e.g., adding **CD**) was not achieved, possibly due to missing steps (e.g., CD was never added).
