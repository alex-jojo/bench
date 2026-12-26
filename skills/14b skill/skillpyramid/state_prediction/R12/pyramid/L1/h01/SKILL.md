---
name: state-prediction-r12-h01
description: |
  Provisional Skill for Trajectory H01 with CD Toggle Reuse
---

### Provisional Skill for Trajectory H01

**Observed Rules:**

- **K1 (AB):**
  - **Disconnected (no path):** Add **AE** (Step 2).
  - **Indirect (path via E):** Add **AB** (Step 5).
  - **Direct (AB present):** Remove **BE** (Step 6).

- **K2 (CD):**
  - [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track]

- **K3 (BE):**
  - **Direct (BE present):** Add **AD** (Step 4).

**Applicability and Notes:**
- Rules are derived from observed steps in H01. Each button's action depends on the pre-press relationship of its inspection pair.
- **Unresolved Cases:** No data confirms or rules out alternative edits for K1/K2 in other relationship states (e.g., what happens if K1 is pressed when AB is indirect but a different path exists?). The K3 rule (add AD) is untested beyond Step 4.
- **Consistency:** The same action and relationship always yield the same edit in H01 (e.g., K2 removing CD when direct, as in Steps 3 and 7). CD track toggling is now encapsulated in the shared `toggle-cd-track` skill.

**Trajectory Evidence:**
- **H01 Steps 2, 5, 6** establish K1's relationship-dependent edits.
- **H01 Steps 1, 3, 7** confirm K2's relationship-dependent edits (now delegated to `toggle-cd-track`).
- **H01 Step 4** defines K3's rule for direct BE.
