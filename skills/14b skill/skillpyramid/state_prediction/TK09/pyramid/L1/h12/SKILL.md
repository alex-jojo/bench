---
name: state-prediction-tk09-h12
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (with shared logic)
---

### Skill: Valve Action Effects Based on Tank Comparisons (with shared logic)

**Observed Rules (Supported by Trajectory H12):**
- This skill relies on the shared `valve-comparison-effect-determination` skill to apply effects based on tank comparisons and predefined rules for the specific scenarios tested in H12.

**Applicability:**  
- The shared skill handles all valve-specific comparison logic and effect application for the tested scenarios in H12.  
- Unresolved cases (e.g., V1 in HIGH/EQUAL, V2 in LOW/EQUAL, V3 in LOW) are not explicitly defined in this skill but are managed by the shared logic if rules exist for them.

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: tank level comparison and effect application]
2. Return the updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons.

## Verification
- Confirm the shared skill correctly identifies the valve-specific effect rules for the tested scenarios in H12.
- Validate that the output levels match the expected changes for the tested scenarios.
- Ensure no tank level is negative after clamping.
