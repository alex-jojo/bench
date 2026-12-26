---
name: state-prediction-r01-h05
description: |
  Evaluates button press effects on track connectivity using track toggle classification
---

### Provisional Skill: Button Press Effects on Track Connectivity

**Supported Rules:**
- **K1 (AB)**: Toggles the presence of the AB track. If AB is present, pressing K1 removes it; if absent, it adds it.
- **K2 (CD)**: Toggles the presence of the CD track. If CD is present, pressing K2 removes it; if absent, it adds it.
- **K3 (BE)**: Toggles the presence of the BE track. If BE is present, pressing K3 removes it; if absent, it adds it.

**Applicability:**
- These rules apply consistently across all observed states in the trajectory. For example:
  - Pressing **K1** in the second step removed AB (present before), and in the fourth step added AB (absent before).
  - Pressing **K2** in the third step removed CD (present before), and in the fifth step added CD (absent before).
  - Pressing **K3** in the first step removed BE (absent before), which contradicts the toggle logic. This edge case requires further analysis.

**Unresolved Cases:**
- **K3 (BE) in the first step**: The initial state lacks BE, but pressing K3 removed it. Possible explanations include a trajectory typo or an implicit rule violating the "same button and relationship always select the same edit" constraint.

**Observations:**
- The trajectory demonstrates that toggling tracks via button presses can achieve the goal (AE, BC, CE) within the budget. For example, pressing K3 (BE) in the fifth step added BE, enabling connectivity between A and E via B, and pressing K2 (CD) in the seventh step added BC, completing the goal.

**Citations:**
- Trajectory **H05** shows K1, K2, and K3 toggling tracks to reach the goal. The final step (pressing K3) confirms the skill's applicability.

## Workflow
1. [reuse skill: track-toggle-classification | when: assessing track state | provides: direct/indirect classification]
2. Apply the toggle action based on the classification result:
   - If the classification is **direct**, remove the track.
   - If **indirect** or **disconnected**, add the track.
3. Validate the resulting connectivity against the goal state.

## Verification
- Confirm the track's presence/absence matches the toggle action.
- Validate the classification aligns with the map state before the press.
- Ensure the resulting connectivity meets the task's goal criteria.

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.
- Assumes the same button and relationship always select the same edit.
- Does not account for indirect paths unless explicitly tracked.
- Respects the "same button and relationship always select the same edit" rule from the inspection_pairs mapping.
