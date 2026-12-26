# Track Modification Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (inspection pair CD) by analyzing the pre-press relationship between C and D and applying the corresponding modification rule.

## Possible Strategies
1. **Classify the pre-press relationship** between C and D:
   - Direct: CD track exists.
   - Indirect: C and D are connected via other stations (e.g., C-B-D).
   - Disconnected: No path exists between C and D.

2. **Apply K2's modification rule** based on the relationship:
   - **Indirect**: Remove a track that is part of the indirect path (e.g., BD).
   - **Disconnected**: Add the CD track.
   - **Direct**: No change (based on evidence from state-prediction-r04-h19).

3. **Update the track map** by applying the identified modification.

## Retrieved Lessons
- **button-action-relationship-based-abstract-pattern**: Provides a generalized framework for determining track modifications based on inspection pair relationships.
- **state-prediction-r04-h12**: For K2, if CD is indirect, remove BD (e.g., Step 1: before: AD, BC, BD, BE; after: AD, BC, BE).
- **state-prediction-r04-h19**: For K2, if CD is indirect, remove BD (Step 2: C-D connected via B-E → remove BD). If disconnected, add CD (Step 4: C-D disconnected → add CD).

## Execution Checklist
1. **Analyze the initial track configuration** for the inspection pair CD:
   - Check if CD exists (direct).
   - Check if C and D are connected via other stations (indirect).
   - Check if no path exists between C and D (disconnected).

2. **Determine the modification**:
   - If **indirect** (C-D connected via B), remove BD.
   - If **disconnected**, add CD.
   - If **direct**, no change.

3. **Apply the modification** to the initial track list:
   - Initial tracks: AB, AC, BC, BD, CE, DE.
   - If BD is removed, the result is AB, AC, BC, CE, DE.

## Cautions
- Ensure accurate relationship classification (e.g., indirect via B, not via other paths).
- Rule application depends on the inspection pair's relationship and may vary in unseen states.
- Assumes consistent button behavior across states (e.g., K2 always removes BD for indirect CD).

Current observations and environment feedback always override this skill.