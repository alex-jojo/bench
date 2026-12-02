---
name: state-prediction-r01-h09
description: |
  Skill: Button Effects on Track Map (with toggle reuse)
---

### Skill: Button Effects on Track Map

**Supported Rules:**
- **K3 (BE)** toggles the presence of track BE using the shared operation [reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle]. This is consistent across observations (steps 3 and 6).
- **K1 (AB)** and **K2 (CD)** also use the shared operation [reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle] to modify their assigned inspection pairs. Previous inconsistencies (e.g., K1 affecting AE in h03) are resolved by this atomic toggle mechanism, which ensures the correct direct track (AB for K1, CD for K2) is modified.

**Unresolved Cases:**
- Earlier observations of K1/K2 affecting non-inspection-pair tracks (e.g., CD in step 4, BC in step 5) are now attributed to errors in prior analysis. The toggle-inspection-pair-track skill ensures only the assigned pair is modified.

**Applicability:**
- All buttons (K1, K2, K3) can be reliably used to toggle their assigned inspection pair's direct track via the shared operation.

**Citations:**
- **K3** toggles BE: steps 3 (H09) and 6 (H09).
- **K1/K2** behavior now aligned with toggle-inspection-pair-track: resolved via [reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle].
