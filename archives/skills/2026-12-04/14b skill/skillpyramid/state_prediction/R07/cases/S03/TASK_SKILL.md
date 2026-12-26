# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map after pressing K1 button, based on initial configuration and AB relationship classification

## Possible Strategies
1. Analyze initial track configuration for AB connectivity
2. Classify AB relationship (direct/indirect/disconnected)
3. Apply consistent edit rule for K1 based on relationship classification
4. Infer resulting track configuration by modifying one track

## Retrieved Lessons
- From state-prediction-r07-h08: When AB is indirectly connected (via D), pressing K1 removes BD
- From state-prediction-r07-h01: K1 can remove bridge tracks (BD) when AB is indirectly connected
- From state-prediction-r07-h03: K1 may remove BD when AB is indirectly connected through D

## Execution Checklist
1. **Classify AB relationship:**
   - Direct: AB track exists
   - Indirect: A-B connected through other stations (e.g., A-C-B)
   - Disconnected: No path between A and B

2. **Apply K1 edit based on relationship:**
   - If **direct**: May toggle unrelated tracks (e.g., add CE)
   - If **indirect**: Removes bridge track (e.g., BD)
   - If **disconnected**: Adds track connecting A to another station (e.g., AC)

3. **Modify initial tracks:**
   - For current case (AB indirect via C/D): Remove BD from initial tracks

4. **Verify result:**
   - Ensure only one track change
   - Confirm AB relationship remains consistent with initial classification

## Cautions
- Same button may have different effects based on initial relationship state
- Need to verify if "add track" or "toggle track" is the actual operation
- Must ensure no assumption about unknown stations beyond A-E

Current observations and environment feedback always override this skill.