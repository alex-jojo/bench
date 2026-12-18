# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button, classifying the inspection pair's relationship before and after the edit.

## Possible Strategies
1. Identify the inspection pair for the target button (K3 → BE)
2. Check if the BE track exists in the current map
3. Apply the toggle rule for K3 (remove BE if present)
4. Analyze connectivity between B and E after the edit

## Retrieved Lessons
- **state-prediction-r05-h05**: K3 toggles the BE track directly
- **state-prediction-r05-h15**: Relationship classification depends on track presence before the press
- **state-prediction-r05-h04**: Connectivity determines indirect paths (e.g., B-D-A-E)

## Execution Checklist
1. **Pre-Press Check**: Confirm BE track exists in current tracks (AB, AD, AE, BC, BD, BE, CD) → **Present**
2. **Relationship Classification**: 
   - Before press: Direct (BE track exists)
   - After press: Indirect (B connected to D-A-E)
3. **Track Edit**: Remove BE track
4. **Post-Press Map**: All tracks except BE (AB, AD, AE, BC, BD, CD)
5. **Final Relationship**: Indirect (B-D-A-E path exists)

## Cautions
- Assumes consistent toggle behavior for K3 (BE)
- Requires accurate initial track state observation
- Connectivity analysis must account for indirect paths through other stations

Current observations and environment feedback always override this skill.