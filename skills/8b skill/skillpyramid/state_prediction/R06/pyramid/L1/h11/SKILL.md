---
name: state-prediction-r06-h11
description: |
  Skill: Button Press Effects Based on Inspection Pairs with Track Connectivity Check
---

[reuse skill: track-presence-connectivity-check | when: determining pre-press relationship | provides: classification of direct, indirect, or disconnected]

**Supported Rules:**
- **K1 (AB):** Toggles the AB track (adds if absent, removes if present).
- **K2 (CD):** Toggles the CD track.
- **K3 (BE):** Toggles the BE track.

**Applicability:**
- These rules apply when the button is pressed in a state where the track exists or does not exist. For example:
  - Pressing **K1** in a state without AB adds AB.
  - Pressing **K3** in a state with BE removes BE.
  - Pressing **K2** in a state with CD removes CD.

**Unresolved Cases:**
- **Conflicting Trajectory Data:** In some steps (e.g., H11's fifth step), pressing **K2** (CD) appears to affect non-CD tracks (e.g., adding BC instead of toggling CD). This could indicate:
  - **Data Errors:** Trajectory inconsistencies or typos.
  - **Unspecified Rules:** Additional rules not captured in the inspection pairs (e.g., indirect edits or state-dependent behavior).
- **Indirect Edits:** The button might affect tracks unrelated to the inspection pair, but this is not explicitly defined in the problem statement.

**Observations from Trajectory H11:**
- **K1 (AB):** Directly toggled AB in steps 2 and 7.
- **K3 (BE):** Directly toggled BE in steps 3 and 4.
- **K2 (CD):** Toggled CD in steps 5 and 6, but step 1 shows an unexpected addition of DE instead of CD. This suggests potential data inconsistency or an untested rule.

**Conclusion:**
The primary rule is that pressing a button toggles the track between the stations in its inspection pair. However, the trajectory contains unexplained discrepancies (e.g., step 1), which may require further investigation. The skill assumes the inspection pair determines the target track for toggling, but exceptions exist.
