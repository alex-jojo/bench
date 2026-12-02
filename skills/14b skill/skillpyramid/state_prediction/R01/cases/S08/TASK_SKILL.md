# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after toggling the direct track between the inspection pair assigned to a button press (K1: AB, K2: CD, K3: BE). Also classify the relationship between the inspection pair before the press.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K2 → CD)
2. Check if the direct track between the pair exists in the current map
3. Toggle the track (add if absent, remove if present)
4. Classify the pre-press relationship (direct/indirect/disconnected) based on connectivity

## Retrieved Lessons
- The toggle-inspection-pair-track skill provides the core mechanism for modifying only the direct track between the inspection pair
- State prediction skills show that indirect connectivity exists when stations are connected through other stations (e.g., C-D via B or E)
- Conflicts in some trajectories suggest verifying the initial state matches observations before applying toggles

## Execution Checklist
1. Confirm the button press (K2) and its assigned inspection pair (CD)
2. Check current tracks for presence of CD:
   - Initial tracks: AB, AC, BC, BD, CE, DE → CD is absent
3. Toggle CD: Add CD to the track map
4. Final track map: AB, AC, BC, BD, CE, DE, CD
5. Classify pre-press relationship for CD:
   - Direct: No (CD absent)
   - Indirect: Yes (C connected to D via B or E)
   - Disconnected: No

## Cautions
- Ensure only the inspection pair's direct track is modified (CD in this case)
- Verify initial state matches observation (current tracks include AB, AC, BC, BD, CE, DE)
- Indirect connectivity may exist through multiple paths (C-B-D and C-E-D in this case)
- Same button can have different effects in different states (though this case follows consistent toggle logic)

Current observations and environment feedback always override this skill.