---
name: state-prediction-r09-h03
description: |
  Skill: Button Action and Relationship Classification
---

### Skill: Button Action and Relationship Classification

**Rules:**
- **Button Action:** Pressing a button toggles the track between the two stations in its inspection pair. For example:
  - **K1 (AB):** Toggles track AB.
  - **K2 (CD):** Toggles track CD.
  - **K3 (BE):** Toggles track BE.
- **Pre-Press Relationship Classification:**
  - **Direct:** If the track between the inspection pair exists.
  - **Indirect:** If the stations are connected through other tracks (e.g., A → D → B for AB).
  - **Disconnected:** If no route exists between the stations.

**Applicability:**
- The rule applies to all button presses in the same instance. The toggle action depends on the current state of the track (present/absent).
- The classification of the relationship (direct, indirect, disconnected) is determined by the **current track map** before the button press.

**Unresolved Cases:**
- **Indirect Connections:** If the inspection pair's stations are not directly connected but are linked via other tracks, the relationship is classified as indirect. For example, if AB is absent but A is connected to D and D to B, the relationship between A and B is indirect.
- **Ambiguity in Multi-Track Paths:** If multiple routes exist (e.g., A → D → B and A → E → B), the classification remains indirect as long as at least one path exists.

**Evidence from Trajectory H03:**
- **K2 (CD):** In the initial state, CD exists (direct). Pressing K2 removes it (disconnected). Later, pressing K2 again adds CD (direct).
- **K1 (AB):** Initially absent (disconnected). Pressing K1 adds AB (direct). Later, pressing K1 again removes AB (disconnected).
- **K3 (BE):** Initially absent (disconnected). Pressing K3 adds BE (direct).

**Example:**
- **Before Pressing K1 (AB):** Track AB is absent. Stations A and B are disconnected.  
- **After Pressing K1 (AB):** Track AB is added. Stations A and B are directly connected.  

**Conclusion:**  
The skill relies on the toggle action of the inspection pair's track and the current connectivity state. Relationships are classified based on direct track presence or indirect paths.
