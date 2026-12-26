# Track State Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing K3 (BE inspection pair) based on the pre-press relationship between B and E.

## Possible Strategies
1. Classify the pre-press relationship of BE (direct/indirect/disconnected)
2. Apply the rule for K3 button press based on that relationship
3. Compute the resulting track configuration by modifying only the target track

## Retrieved Lessons
- From state-prediction-r05-h05: K3 removes BE when BE is direct (confirmed in step H05-6)
- From state-prediction-r05-h19: K3 removes the inspection pair track when it's direct (confirmed in step H19-3)
- From state-prediction-r05-h20: K3 removes BE when BE is direct (confirmed in step H20-7)

## Execution Checklist
1. **Classify BE relationship**:
   - Check if BE track exists in current tracks (direct)
   - If no BE track exists, check if B and E are connected via other stations (indirect)
   - If no connection exists, classify as disconnected

2. **Apply K3 rule**:
   - If BE is direct: Remove BE track
   - If BE is disconnected: Add BE track (not needed here)
   - If BE is indirect: Add BE track (not needed here)

3. **Compute result**:
   - Start with current tracks: AB, AC, AE, BC, BD, BE, CD
   - Remove BE track (as BE is direct)
   - Final tracks: AB, AC, AE, BC, BD, CD

## Cautions
- The same action can have different effects in different states; always verify the pre-press relationship
- Some skills note inconsistencies (e.g., K3 removing BD instead of BE in some cases), but the most consistent rule is to toggle the inspection pair's track when it's direct
- This solution assumes the direct relationship rule applies here, as BE is explicitly present in the initial tracks

Current observations and environment feedback always override this skill.