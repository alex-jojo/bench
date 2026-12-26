# Track Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD inspection pair) based on the pre-press relationship classification between C and D.

## Possible Strategies
1. Classify the relationship between C and D (direct/indirect/disconnected)
2. Apply the rule for K2 based on the relationship:
   - If indirect (connected via E), remove a track from the indirect path (e.g., DE)
   - If disconnected, add a track incident to C (e.g., BC)
   - If direct, remove CD

## Retrieved Lessons
- From state-prediction-r10-h13: When K2 is pressed and CD is indirectly connected (via E), the track DE is removed (as seen in Step 1 of H13).
- From state-prediction-r10-h08: When CD is disconnected, K2 adds a track incident to C (e.g., BC).
- From state-prediction-r10-h17: When CD is disconnected, K2 removes a track connected to D (e.g., DE).

## Execution Checklist
1. **Classify CD relationship**:
   - Direct: Check if CD is present in the track list.
   - Indirect: Check if C and D are connected through other stations (e.g., C-B-D or C-E-D).
   - Disconnected: No connection exists between C and D.

2. **Apply K2 rule based on relationship**:
   - **Indirect (connected via E)**: Remove DE (as per H13 and H17 examples).
   - **Disconnected**: Add BC (as per H08 example).
   - **Direct**: Remove CD (as per H17 example).

3. **Update the track list**:
   - Remove DE from the current tracks if the relationship is indirect.
   - Add BC if disconnected.
   - Remove CD if direct.

## Cautions
- The rule for indirect CD relationships (removing DE) is based on specific examples and may vary in other states.
- If the relationship classification is incorrect, the edit will be wrong.
- Always verify the pre-press relationship using full connectivity analysis.

Current observations and environment feedback always override this skill.