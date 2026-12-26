---
name: state-prediction-r01-h18
description: |
  Provisional Skill for Instance H18 using toggle-inspection-pair-track
---

### Provisional Skill for Instance H18

**Observed Button Effects:**
- **K1 (AB):** Removes AB when present (Step 2), but adds AE and removes CD in subsequent steps (inconsistencies).
- **K2 (CD):** Removes AC when CD is present (Step 1), adds BC/AD (inconsistencies).
- **K3 (BE):** Removes BE when present (Step 7), removes DE when BE is absent (Step 8).

**Supported Rules:**
- **K3 removes BE** when present (Step 7).
- **K1 removes AB** when present (Step 2).

**Unresolved Cases:**
- Inconsistencies in K1/K2 actions (e.g., modifying AE, CD, AC, BC, AD) suggest untested rules or data errors.
- K3's removal of DE (Step 8) is unexplained by its inspection pair.

**Conclusion:**
This skill relies on the toggle-inspection-pair-track operation for consistent actions (e.g., K3 removing BE, K1 removing AB). Inconsistencies with other tracks (AE, CD, AC, BC, AD) are outside this skill's scope and require further validation.

## Workflow
[reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]

## Verification
- Confirm the direct track between the inspection pair's stations is toggled (added if absent, removed if present).
- Ensure no other tracks are modified beyond the inspection pair's direct connection.

## Constraints / Guardrails
- Applies only to the direct track between the inspection pair's stations (AB for K1, CD for K2, BE for K3).
- Does not affect indirect connections or unrelated tracks.
- Assumes inspection pair mapping is accurate (AB/K1, CD/K2, BE/K3).
- Inconsistencies involving unrelated tracks (e.g., K1 modifying AE/CD) are untested and outside this skill's scope.
