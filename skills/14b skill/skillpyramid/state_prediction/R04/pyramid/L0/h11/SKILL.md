---
name: state-prediction-r04-h11
description: |
  Provisional Skill for Button K2 (CD)
---

### Provisional Skill for Button K2 (CD)

**Observed Rules:**
- **When CD is disconnected (no route exists between C and D):** Pressing K2 adds the direct track **CD**.
- **When CD is indirectly connected (via other stations):** Pressing K2 removes the track **BD**.
- **When CD is directly connected (track CD exists):** Pressing K2 removes the track **BE**.

**Applicability:**
- These rules apply to the trajectory **H11**, where:
  - **Step 2:** CD was indirectly connected (via A-B-D), and **BD** was removed.
  - **Step 3:** CD was disconnected, and **CD** was added.
  - **Step 4:** CD was directly connected, and **BE** was removed.

**Unresolved Cases:**
- The rules are derived from a single trajectory and may not generalize to other states. For example, if CD is indirectly connected via a different path (e.g., C-E-D), the action might target a different track (e.g., **CE** or **ED**).
- The choice of specific tracks to add/remove (e.g., **BD** vs. **BE**) might depend on unobserved factors or other rules not tested in this instance.

**Citations:**
- Trajectory **H11** confirms the observed effects of K2 under different CD relationships.
