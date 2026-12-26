---
name: state-prediction-r06-h17
description: |
  Provisional Skill for Button Press Effects
---

### Provisional Skill for Button Press Effects

**Supported Rules:**
- Pressing a button toggles the presence of the track between the two stations in its inspection pair. If the track exists, it is removed; if not, it is added.
  - **Trajectory H17, Step 5**: Pressing **K1 (AB)** when AB was absent added it to the map (`before` lacked AB, `after` included AB).
  - **Trajectory H17, Step 7**: Pressing **K3 (BE)** toggled the BE track using the [reuse skill: button-toggle-be-track | when: K3 pressed | provides: BE track toggle].

**Unresolved Cases:**
- **Trajectory H17, Step 1**: Pressing **K2 (CD)** when CD was absent did not add CD (unexpected, as the rule would predict CD addition). The observed removal of **AC** instead is inconsistent with the inspection pair (CD) and suggests either a data error or an untested interaction.
- **Trajectory H17, Step 2**: Pressing **K2 (CD)** when CD was absent added **DE** instead of CD (conflicts with the rule and implies an untested possibility).

**Applicability:**
- The rule applies when the inspection pair’s track is directly affected (i.e., toggled). It does not account for indirect or disconnected relationships in this trajectory, as only direct toggling of the inspection pair’s track was observed in confirmed cases.

**Unconfirmed Possibilities:**
- The button might affect other tracks if the inspection pair is disconnected or indirectly connected (e.g., Step 2, Step 3), but this is not ruled out by the evidence. Further testing is needed to confirm or refute this.
