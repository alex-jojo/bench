---
name: state-prediction-r11-h15
description: |
  Provisional Skill for Instance with Track Toggle Reuse
---

### Provisional Skill for Instance

**Observed Rules:**
- **K3 (BE)** toggles the presence of **BE** and other tracks involving **E** (e.g., AE, CE, DE) depending on the current state. In this trajectory, pressing K3:
  - Removed **CE** in H15-step1 (initial state).
  - Added **AE** in H15-step4.
  - Added **BE** in H15-step6.
  - Added **AC** in H15-step7.
- **K2 (CD)** toggles **CD** and other tracks involving **D** (e.g., AD, DE) depending on the state. In this trajectory:
  - Removed **AD** in H15-step2.
  - Added **DE** in H15-step5.
  - Added **CD** in H15-step8.
- **K1 (AB)** exhibits inconsistent effects (e.g., removing BD) that may indicate untested interactions or data inconsistencies.

**Applicability:**
- The observed effects of **K3** and **K2** align with adding/removing tracks involving their respective stations (E for K3, D for K2). However, **K1**'s effects (e.g., removing BD) do not match its inspection pair (AB), indicating a possible misalignment or untested behavior.

**Unresolved Cases:**
- The **K1 (AB)** button's effect (e.g., removing BD) is unexplained and may involve untested interactions or errors in the trajectory.
- The same button (e.g., **K3**) can have varying effects (e.g., removing CE vs. adding AE/BE/AC), which conflicts with the rule that the same button and relationship always select the same edit. This suggests either untested scenarios or data inconsistencies.

## Workflow
1. For **K1 (AB)**, [reuse skill: track-toggle-inspection-pair | when: K1 press | provides: toggle AB track].
2. For **K2 (CD)**, [reuse skill: track-toggle-inspection-pair | when: K2 press | provides: toggle CD track].
3. For **K3 (BE)**, [reuse skill: track-toggle-inspection-pair | when: K3 press | provides: toggle BE track].
4. Verify that the inspection pair's track is toggled (added if absent, removed if present) and note any additional track changes as potential anomalies.

## Verification
Confirm that the track between the inspection pair's stations has been flipped (removed if present, added if absent). Note any unexpected changes to other tracks as discrepancies requiring further investigation.

## Constraints / Guardrails
- Only affects the track between the assigned inspection pair stations (AB, CD, or BE) via the shared toggle mechanism.
- Does not consider indirect connections or other tracks.
- Assumes the same button and relationship always select the same edit, though observed inconsistencies may require validation.
- **K1 (AB)** may exhibit unexplained side effects (e.g., altering BD) that are not covered by the shared toggle logic.

## Output
The track between the inspection pair's stations is toggled (added or removed) based on its presence/absence in the current state, with any additional anomalies documented for further analysis.
