# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (which inspects CD relationship) by applying rules based on the pre-press relationship between C and D.

## Possible Strategies
1. Analyze current tracks for CD connectivity
2. Classify CD's relationship as indirect (connected via other stations)
3. Apply K2's rule for indirect relationships: remove a track from the indirect path (e.g., DE)
4. Update track map with the edit

## Retrieved Lessons
- From **state-prediction-r10-h13**: When K2 is pressed and CD is indirectly connected (via E), the action removes a track from the indirect path (e.g., DE).
- From **state-prediction-r10-h01**: K2 actions for indirect relationships involve modifying tracks connected to the inspection pair's stations (C or D).
- From **state-prediction-r10-h17**: For K2, when CD is disconnected, remove a track connected to D (e.g., DE). This aligns with the indirect case when the indirect path includes DE.

## Execution Checklist
1. **Check CD connectivity**: 
   - Current tracks: AB, AC, AD, AE, BC, BD, CE, DE
   - C is connected to A, B, E
   - D is connected to A, B, E
   - Path C-A-D, C-B-D, C-E-D exist → **indirect relationship**

2. **Apply K2 rule for indirect CD**:
   - Remove a track from the indirect path (e.g., DE)

3. **Update track map**:
   - Remove DE from the original list

## Cautions
- Assumes consistent rule application across states (e.g., removing DE when indirect)
- May fail if the rule table specifies different target tracks for indirect CD
- Does not account for potential exceptions or alternate target tracks

Current observations and environment feedback always override this skill.