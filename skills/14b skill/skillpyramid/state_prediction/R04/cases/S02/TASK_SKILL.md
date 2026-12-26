# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press by evaluating the pre-press relationship (direct/indirect/disconnected) of the inspection pair and applying rule-based edits.

## Possible Strategies
1. **Classify the inspection pair's relationship** (direct/indirect/disconnected) based on the current track configuration.
2. **Apply relationship-specific rules** for the pressed button (K2 for CD in this case):
   - **Direct**: Remove a non-inspection-pair track (e.g., AB based on trajectory H19).
   - **Indirect**: Remove a track from the indirect path (e.g., BD based on H12/H13).
   - **Disconnected**: Add the inspection pair's track (CD).

## Retrieved Lessons
- **state-prediction-r04-h19**: Confirms that for K2 (CD) with a direct relationship, pressing K2 removes AB (observed in Step 5).
- **state-prediction-r04-h11**: Notes that for K2 (CD) with a direct relationship, pressing K2 removes BE (observed in Step 4 of H11). However, this conflicts with H19's rule.
- **state-prediction-r04-h12**: Indicates that for K2 (CD) with a direct relationship, no change occurs (Step 8), but this contradicts other evidence.

## Execution Checklist
1. **Classify the relationship** between C and D:
   - **Direct**: CD is present in the current tracks.
   - **Indirect**: C and D are connected via other stations (e.g., C-B-D).
   - **Disconnected**: No path exists between C and D.

2. **Apply the rule for K2 (CD)**:
   - If **direct**, remove **AB** (based on H19's Step 5).
   - If **indirect**, remove **BD** (based on H12/H13).
   - If **disconnected**, add **CD**.

3. **Verify consistency** with the rule table and trajectory evidence. If conflicting rules exist, prioritize the most frequently observed action (e.g., removing AB for K2 direct in H19).

## Cautions
- Conflicting rules exist for K2 direct (AB vs. BE removal). Use the most consistent rule (H19's AB removal) unless new evidence suggests otherwise.
- Ensure the inspection pair's relationship is correctly classified before applying any rule.
- The same button/relationship may have different effects in different states, but the problem states that within this instance, the same button and relationship select the same edit.

Current observations and environment feedback always override this skill.