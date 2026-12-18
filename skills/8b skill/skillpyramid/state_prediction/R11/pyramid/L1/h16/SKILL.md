---
name: state-prediction-r11-h16
description: |
  Skill: Button Press Toggles Inspection Pair Track with Relationship Check
---

### Skill: Button Press Toggles Inspection Pair Track with Relationship Check

**Supported Rules:**
- **K1 (AB):** Pressing K1 toggles the AB track. If AB is absent, it is added; if present, it is removed.
- **K2 (CD):** Pressing K2 toggles the CD track. If CD is absent, it is added; if present, it is removed.
- **K3 (BE):** Pressing K3 toggles the BE track. If BE is absent, it is added; if present, it is removed.

**Observations from Trajectory H16:**
- **Step 1 (K2):** CD was added (initial tracks lacked CD, after press included it).
- **Step 2 (K1):** AB was removed (initial tracks included AB, after press excluded it).
- **Step 3 (K1):** AB was added (initial tracks excluded AB, after press included it).
- **Step 4 (K3):** BE was removed (initial tracks included BE, after press excluded it), but the final tracks include BE. This inconsistency suggests a possible error in the step, though the terminal goal was achieved.

**Unresolved Case:**
- **Step 4 (K3):** The after tracks include BE despite pressing K3 (BE), which should toggle BE. This contradicts the expected behavior, but the terminal reward indicates the goal was met. This could imply an unaccounted track addition (e.g., AC) via an unspecified mechanism, or a data entry error in the trajectory.

**Conclusion:**
The rule that button presses toggle the track between their inspection pair stations is consistently supported by the trajectory, except for the final step. This skill is applicable for future tasks, with the caveat that edge cases (e.g., track additions not tied to inspection pairs) may require further investigation.

## Workflow
1. [reuse skill: track-relationship-classifier | when: before button press | provides: relationship classification]
2. Verify the pre-press relationship (direct/indirect/disconnected) of the inspection pair.
3. Execute the button press to toggle the track between the inspection pair stations.

## Verification
- Confirm the relationship classification matches the current map state.
- Validate that the toggle action correctly modifies the track presence based on the inspection pair.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).
- Relies on the track-relationship-classifier for accurate relationship determination.
