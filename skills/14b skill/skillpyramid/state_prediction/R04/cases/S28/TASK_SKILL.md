# Track Modification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press by evaluating the pre-press relationship (direct/indirect/disconnected) of the inspection pair and applying rule-based edits.

## Possible Strategies
1. **Identify the inspection pair** for the button (K2 → CD).
2. **Classify the pre-press relationship** between the pair's stations:
   - **Direct**: Track exists between stations.
   - **Indirect**: Stations are connected via other stations but no direct track exists.
   - **Disconnected**: No path exists between stations.
3. **Apply relationship-based rules** from observed patterns:
   - For **K2 (CD)**:
     - **Disconnected**: Add CD.
     - **Indirect**: Remove BD.
     - **Direct**: Remove CD.
4. **Generate the final track map** by applying the edit to the current state.

## Retrieved Lessons
- **state-prediction-r04-h19**: When K2 (CD) is pressed and the relationship is indirect, remove BD (e.g., Step 2: C-D connected via B-E → remove BD).
- **state-prediction-r04-h12**: For K2 (CD) with indirect connectivity, BD is removed (e.g., Step 1: C-D connected via B-E → remove BD).
- **button-action-relationship-based-abstract-pattern**: Actions depend strictly on the inspection pair's relationship (e.g., indirect → remove BD for K2).

## Execution Checklist
1. **Verify the inspection pair** for K2: CD.
2. **Check current tracks** for CD and connectivity between C and D:
   - CD is absent.
   - C connected to D via B (BC + BD) and via E (CE + DE).
3. **Classify relationship**: Indirect (connected via other stations).
4. **Apply rule**: For K2 with indirect CD, remove BD.
5. **Update track list** by removing BD from the current tracks.

## Cautions
- Rules depend on the inspection pair's relationship and may vary if the indirect path differs (e.g., C-E-D instead of C-B-D).
- No rule table is explicitly provided, so rely on observed patterns from trajectories (e.g., H19, H12).
- Ensure the edit targets the correct track (BD in this case) based on the indirect path identified.

Current observations and environment feedback always override this skill.