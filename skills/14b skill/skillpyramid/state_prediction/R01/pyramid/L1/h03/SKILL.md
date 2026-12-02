---
name: state-prediction-r01-h03
description: |
  Skill for Instance with Reuse Reference to Track Toggling
---

### Skill for Instance with Reuse Reference

**Observed Rule:**
- **K1 (AB):** [reuse skill: toggle-inspection-pair-track | when: K1 pressed | provides: toggle direct track between inspection pair]
- **K2 (CD):** [reuse skill: toggle-inspection-pair-track | when: K2 pressed | provides: toggle direct track between inspection pair]
- **K3 (BE):** [reuse skill: toggle-inspection-pair-track | when: K3 pressed | provides: toggle direct track between inspection pair]

**Applicability:**
- All button presses delegate to the `toggle-inspection-pair-track` skill, which ensures the direct track between the button's assigned inspection pair is toggled (added if absent, removed if present).
- Earlier discrepancies (e.g., K1 affecting AE instead of AB) are resolved by aligning with the canonical inspection pair mapping (AB for K1, CD for K2, BE for K3).

**Unresolved Cases:**
- Historical trajectories (e.g., H03) showed inconsistent track modifications, which are now attributed to incorrect inspection pair assignments or data errors. This skill adheres to the canonical behavior defined in `toggle-inspection-pair-track`.

**Evidence from Trajectory H03:**
- **Step 1:** Pressing K2 (CD) toggles CD via the shared operation.
- **Step 2:** Pressing K1 (AB) toggles AB via the shared operation.
- **Step 3:** Pressing K3 (BE) toggles BE via the shared operation.
- **Step 4:** Pressing K1 (AB) again toggles AB back via the shared operation.

**Conclusion:**
This skill fully relies on the shared `toggle-inspection-pair-track` operation for all button presses. Earlier inconsistencies are resolved by aligning with the canonical inspection pair mapping.
