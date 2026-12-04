---
name: state-prediction-r03-h07
description: |
  Skill: Toggle Track Between Assigned Pair Using State-Dependent Logic
---

### Skill: Toggle Track Between Assigned Pair Using State-Dependent Logic

**Observations from Trajectory H07:**
- Pressing **K3 (BE)** when **BE** is present (direct) removes it (Step 1).
- Pressing **K2 (CD)** when **CD** is absent (disconnected) adds it (Step 3).
- Pressing **K1 (AB)** when **AB** is present (direct) removes it (Step 5).
- Pressing **K2 (CD)** when **CD** is present (direct) removes it (Step 6).

**Supported Rules:**
- **State-Dependent Toggle:** The button press toggles a track connected to the inspection pair, with the specific track determined by the pre-press relationship between the pair's stations. This logic is delegated to the `button-toggle-state-dependent-track` skill.

**Workflow:**
[reuse skill: button-toggle-state-dependent-track | when: button press (K1, K2, K3) | provides: state-dependent track toggle for inspection pair]

**Verification:**
- Confirm that the toggle action aligns with the pre-press relationship classification (direct, indirect, disconnected).
- Ensure the modified track is connected to the inspection pair's stations.
- Validate adherence to the rule that "the same button and relationship always select the same edit."

**Constraints / Guardrails:**
- The track toggled must be connected to at least one station in the inspection pair.
- This skill relies on accurate pre-press relationship classification.

**Output:**
A track modification (addition or removal) determined by the `button-toggle-state-dependent-track` skill based on the pre-press relationship.
