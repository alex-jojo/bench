# Track Modification Prediction for Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press by evaluating the pre-press relationship of the inspection pair and applying rule-based edits.

## Possible Strategies
1. **Classify the pre-press relationship** between the inspection pair's stations (direct, indirect, disconnected).
2. **Apply relationship-based modification rules**:
   - **Indirect**: Remove a track that is part of the existing indirect path between the inspection pair.
   - **Disconnected**: Add the direct track between the inspection pair.
   - **Direct**: No change (or remove the direct track, depending on specific rules).
3. **Update the track map** by applying the identified edit.

## Retrieved Lessons
- **button-action-relationship-based-abstract-pattern**: Relationship classification (direct/indirect/disconnected) determines the type of edit (add/remove).
- **state-prediction-r04-h12**: For K2 (CD), if the relationship is indirect (connected via other stations), remove a track from the existing path (e.g., BD).
- **state-prediction-r04-h13**: For K2 (CD), if the relationship is indirect, remove a track (e.g., BD) that is part of the indirect connection.

## Execution Checklist
1. **Classify the pre-press relationship** between C and D:
   - Direct: CD exists (not the case here).
   - Indirect: C and D are connected via other stations (e.g., C-B-D or C-E-D).
   - Disconnected: No path exists (not the case here).
   - *Result*: Indirect (C and D are connected via B and E).

2. **Apply the rule for K2 (CD) with indirect relationship**:
   - Remove a track that is part of the indirect path (e.g., BD).

3. **Update the track map**:
   - Remove BD from the current tracks: AB, AC, AD, BC, BD, CE, DE → AB, AC, AD, BC, CE, DE.

## Cautions
- The rule for K2 (CD) when indirect assumes removal of a track from the existing path (e.g., BD). This may vary depending on the specific path configuration.
- No rule table is provided, so assumptions about edit operations must be validated against observed patterns.
- Relationship classification depends on path existence, not just direct tracks.

Current observations and environment feedback always override this skill.