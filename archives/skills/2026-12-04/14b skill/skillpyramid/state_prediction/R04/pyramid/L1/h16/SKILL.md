---
name: state-prediction-r04-h16
description: |
  Provisional Skill: Button Press Effects on Track Map (Revised)
---

### Provisional Skill: Button Press Effects on Track Map (Revised)

**Observed Rules:**
- **K1 (AB):** Delegates track toggling to [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle AB based on pre-press relationship]
- **K2 (CD):** Delegates track toggling to [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle CD based on pre-press relationship]
- **K3 (BE):** Delegates track toggling to [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle BE based on pre-press relationship]

**Unresolved Cases:**
- **K3 (BE) in Step 4:** Pressing K3 added **AC** instead of BE. This contradicts the inspection pair (BE) and is untested in other steps. Could be a data inconsistency or a secondary effect.
- **K1 (AB) in Step 5:** Pressing K1 added **CE** instead of toggling AB. This may indicate a different rule or an error in the trajectory data.

**Applicability:**
- The toggling behavior for K1, K2, and K3 aligns with their inspection pairs in most observed steps (Steps 1, 3, 6, 2). However, the data contains inconsistencies (Steps 4, 5, 8) that require further validation.

**Conclusion:**
- **K1, K2, K3** now delegate their core toggle behavior to the shared `track-toggle-inspection-pair` skill. Conflicting steps (e.g., K3 adding AC) remain unexplained and require additional data to resolve.
