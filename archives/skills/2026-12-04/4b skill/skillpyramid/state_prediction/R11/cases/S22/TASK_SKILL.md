# Track Toggle Prediction for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the BE pair before the press based on current connectivity.

## Possible Strategies
1. **Classify BE before the press**: Check if BE is directly connected (present) or indirectly connected (via other tracks). 
2. **Toggle BE**: Press K3 to add or remove the BE track based on its current state.
3. **Update the track map**: Remove BE if it was present, or add it if it was absent.

## Retrieved Lessons
- **state-prediction-r11-h07**: BE is classified as indirect before the press if no direct track exists, but this depends on the current track state. 
- **track-toggle-by-inspection-pair**: K3 toggles the BE track. If BE is present, it is removed; if absent, it is added.
- **state-prediction-r11-h01**: The toggle action depends on the current state of the track for the inspection pair.

## Execution Checklist
1. **Check current track state**: BE is present in the initial tracks (AB, AE, BC, BD, BE, CE, DE).
2. **Classify BE before the press**: Since BE is directly connected (present), it is classified as **direct**.
3. **Toggle BE**: Pressing K3 removes BE (as it is present).
4. **Update track map**: Remove BE from the list of tracks.
5. **Verify new state**: Confirm that BE is no longer present in the track map.

## Cautions
- Ensure consistent application of toggle logic across all inspection pairs. 
- Verify that classification aligns with current track states before any action. 
- If K3's effect deviates from toggling BE (e.g., modifying other tracks), re-evaluate the button's behavior based on environment feedback.

Current observations and environment feedback always override this skill.