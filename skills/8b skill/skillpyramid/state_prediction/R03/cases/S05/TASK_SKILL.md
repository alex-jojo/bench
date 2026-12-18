# Track Map Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 by analyzing the pre-press relationship of the inspection pair BE and applying the button's toggle effect.

## Possible Strategies
1. Verify pre-press track presence for inspection pair BE
2. Classify BE relationship (direct/indirect/disconnected)
3. Apply K3 button's toggle effect on BE track
4. Predict complete track map after state change

## Retrieved Lessons
- **state-prediction-r03-h06**: Button effects are determined by inspection pair relationships and fixed track edits.
- **state-prediction-r03-h11**: Relationships are classified based on direct connectivity, with indirect paths through other stations.
- **state-prediction-r03-h09**: K3 (BE) toggles DE track presence, but this conflicts with direct BE track logic.

## Execution Checklist
1. **Pre-Press Inspection**:
   - Confirm current tracks: AB, AC, AD, AE, BC, CE, DE
   - Check BE track presence: **Not present**

2. **Relationship Classification**:
   - B is connected to C (BC)
   - C is connected to E (CE)
   - Path exists through C → **Indirect connection**

3. **Button Effect Application**:
   - **K3 (BE)**: Toggles BE track (based on inspection pair relationship)
   - **BE not present** → **Add BE track**

4. **Post-Press Track Map**:
   - **Added Track**: BE
   - **Final Tracks**: AB, AC, AD, AE, BC, CE, DE, BE

## Cautions
- Conflicts exist between rule tables (e.g., K3 toggling DE vs. BE). Prioritize inspection pair relationship logic.
- Ensure no unintended track modifications beyond the specified toggle.
- Verify relationship classification accuracy before applying edits.

Current observations and environment feedback always override this skill.