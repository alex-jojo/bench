# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press based on the inspection pair's pre-press relationship (direct, indirect, disconnected).

## Possible Strategies
1. Determine the pre-press relationship between the inspection pair (CD for K2).
2. Toggle the track between the pair: remove if direct, add if indirect/disconnected.
3. Update the track map and reclassify the pair's relationship post-press.

## Retrieved Lessons
- **button-press-track-toggle-based-on-relationship**: Core rule - toggle the inspection pair's track based on pre-press connectivity status (remove if direct, add if indirect/disconnected).
- **state-prediction-r09-h10**: Confirmed that K2 removes CD when direct and adds CD when disconnected/indirect (with some unresolved exceptions where other tracks were modified).

## Execution Checklist
1. **Check current tracks**: Identify if CD exists in the initial state (`before` list).
2. **Classify relationship**:
   - Direct: CD is present.
   - Indirect/Disconnected: CD is absent but C and D are connected via other stations.
3. **Toggle track**:
   - If direct: Remove CD.
   - If indirect/disconnected: Add CD.
4. **Update track map**: Modify the `before` list to reflect the toggle.
5. **Reclassify relationship**: After toggle, determine if CD is now direct (present) or disconnected (absent with no path).

## Cautions
- Same button may have different effects in different initial states (e.g., K2 added BD instead of CD in some cases).
- Ensure accurate pre-press relationship classification before applying the toggle.
- Exceptions where non-assigned tracks are modified (e.g., BD instead of CD) are untested and require further validation.

Current observations and environment feedback always override this skill.