---
name: state-prediction-r12-h16
description: |
  Provisional Skill for Trajectory H16
---

### Provisional Skill for Trajectory H16

**Observed Rules:**
- **K1 (AB inspection pair):**
  - If **AB is disconnected** (no route between A and B), **add AE** (e.g., step 1 of H16).
  - If **AB is indirect** (connected via E), **add AB** (e.g., step 2 of H16).
  - If **AB is direct** (AB present), **remove AE** (e.g., step 5 of H16).
- **K2 (CD inspection pair):**
  [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track based on connectivity]
- **K3 (BE inspection pair):**
  - If **BE is direct** (BE present), **add AD** (e.g., step 4 of H16).  
  *(Untested possibility: No other observations for K3 in this trajectory.)*

**Unresolved Cases:**
- K3's behavior when BE is disconnected or indirect is not observed in this trajectory.
- K2's behavior when CD is connected (e.g., removal) is now handled by the reusable toggle-cd-track skill.
- K1's behavior when AB is connected via other paths (beyond E) is not explicitly validated.

**Evidence:**
- Trajectory H16 confirms K1's edits depend on AB's connectivity state.
- K2's CD toggle logic is now encapsulated in the reusable skill.
- K3 adds AD when BE is direct (step 4 of H16), but this may be specific to this context.
