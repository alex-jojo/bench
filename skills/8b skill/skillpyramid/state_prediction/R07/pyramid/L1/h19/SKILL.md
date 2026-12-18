---
name: state-prediction-r07-h19
description: |
  Skill: Button Edit Rules Based on Pre-Press Relationship with Reused Toggle Operation
---

### Skill: Button Edit Rules Based on Pre-Press Relationship with Reused Toggle Operation

**Supported Rules:**
1. **K1 (AB):**
   - **Action:** Toggle the track between stations A and B.
   - *Applicability:* Observed in steps 2 and 5 of trajectory H19.

2. **K2 (CD):**
   - **Action:** Toggle the track between stations C and D.
   - *Applicability:* Observed in step 4 of trajectory H19.

3. **K3 (BE):**
   - **Action:** Toggle the track between stations B and E.
   - *Applicability:* Observed in steps 1 and 3 of trajectory H19.

**Unresolved Cases:**
- **K1:** No evidence for relationships involving **CE** or **BD** beyond the observed cases. For example, if AB is indirect (no direct track), the rule assumes BD is present to remove. However, this is not tested in the provided data.
- **K2:** No evidence for relationships where CD is present (direct). The rule only applies when CD is absent.
- **K3:** No evidence for scenarios where BE is indirect but not connected via other stations (e.g., if BE is absent and stations B/E are disconnected).

**Observations from Trajectory H19:**
- **Step 1 (K3):** BE was indirect (connected via D), so added BE.
- **Step 2 (K1):** AB was direct, so added CE.
- **Step 3 (K3):** BE was direct, so removed BE.
- **Step 4 (K2):** CD was disconnected, so removed CD.
- **Step 5 (K1):** AB was disconnected, so removed BD.

## Workflow
1. Identify the inspection pair (e.g., "AB" for K1).
2. [reuse skill: toggle-inspection-pair-track | when: button press detected | provides: track toggle operation]
3. Update the map state to reflect the toggled track.

## Verification
- Confirm that the track between the inspection pair stations is present or absent based on the toggle action.
- Ensure no other tracks are modified outside the inspection pair.

## Constraints / Guardrails
- Only affects the track directly specified by the inspection pair.
- Does not handle indirect connections or other track modifications beyond the inspection pair.

## Output
The updated map state with the toggled track between the inspection pair stations.
