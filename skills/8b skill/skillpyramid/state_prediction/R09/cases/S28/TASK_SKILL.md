# Track Map Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by analyzing the pre-press relationship between stations C and D and applying the button's edit rule.

## Possible Strategies
1. **Identify Inspection Pair**: K2 is assigned to stations C and D.
2. **Check Current Track State**: Determine if the direct track CD exists in the current map.
3. **Classify Relationship**: 
   - **Direct**: CD track exists.
   - **Indirect**: CD is connected via other stations (e.g., B via BC and BD).
   - **Disconnected**: No route exists between C and D.
4. **Apply Button Rule**: 
   - If **direct**, remove CD.
   - If **indirect**, remove a track connected to C or D (e.g., BC, BD, AD).
   - If **disconnected**, add CD.
5. **Predict Resulting Map**: Update the track list based on the edit.

## Retrieved Lessons
- **state-prediction-r09-h17**: K2 toggles the CD track (adds if absent, removes if present).
- **state-prediction-r09-h05**: For indirect relationships, K2 removes a track connected to C or D (e.g., BC, BD, AD).
- **state-prediction-r09-h07**: Button presses follow consistent rules, but exceptions may exist in edge cases.

## Execution Checklist
- **Verify Current Tracks**: Confirm CD is absent (initial observation: current tracks do not include CD).
- **Classify Relationship**: 
  - C is connected to B (BC), D is connected to B (BD). 
  - Path via B exists → **indirect** relationship.
- **Apply Rule**: Since relationship is indirect, K2 removes a track connected to C or D. 
  - Possible candidates: BC, BD, AD.
  - Example from state-prediction-r09-h05: K3 (BE) removes AD when relationship is indirect.
- **Predict Edit**: Remove a track connected to C or D (e.g., AD).
- **Update Map**: Remove AD, retain all other tracks (AB, AE, BC, BD, BE, CE, DE), and add CD (based on toggle rule).

## Cautions
- **Ambiguity in Track Removal**: The exact track removed by K2 may depend on state-specific interactions. 
- **Rule Consistency**: While state-prediction-r09-h17 suggests toggling CD, indirect relationships may trigger removal of other connected tracks (e.g., AD).
- **Edge Cases**: Trajectory anomalies (e.g., K3 removing AD) suggest potential exceptions. Verify rules with additional observations.

Current observations and environment feedback always override this skill.