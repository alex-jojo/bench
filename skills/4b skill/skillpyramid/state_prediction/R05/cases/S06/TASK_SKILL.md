# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K2 (CD) and classify the pair CD as direct, indirect, or disconnected before the press.

## Possible Strategies
1. Analyze the initial track configuration to determine the current relationship between stations C and D.
2. Apply the consistent button effect for K2 (CD) to update the track map.
3. Classify the pair CD based on the updated track map.

## Retrieved Lessons
- **Consistent Button Effect**: Pressing K2 (CD) adds or removes the track between C and D. (state-prediction-r05-h12)
- **Track Connectivity**: Stations are classified as direct (direct track), indirect (connected via intermediaries), or disconnected (no route). (state-prediction-r05-h15)

## Execution Checklist
1. **Current Tracks**: AB, AC, AE, BD, CE, DE.
2. **Check CD Presence**: CD is not present in the initial tracks.
3. **Apply K2 Effect**: Add CD (since it's not present).
4. **Classify CD Pair**: 
   - Before pressing: C and D are connected via E (CE and DE), so **indirect**.
   - After pressing: CD is added, making them **direct**.

## Cautions
- Button effects are consistent across states, but initial track composition may alter outcomes.
- Ensure the classification is based on the track map **before** the press.
- Verify that the button's effect (add/remove) aligns with the problem's rule of consistent edits.