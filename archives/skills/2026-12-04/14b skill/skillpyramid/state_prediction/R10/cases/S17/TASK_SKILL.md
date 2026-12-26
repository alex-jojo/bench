# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configurations after a single button press operation

## Possible Strategies
1. Identify the inspection pair from the button action (K1=AB, K2=CD, K3=BE)
2. Check if the inspection pair's track is present in the current state
3. Apply toggle operation (present → absent, absent → present)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r10-h12: Button presses toggle the track between the inspection pair stations (e.g., K2 toggles CD, K3 toggles BE, K1 toggles AB)
- From state-prediction-r10-h19: When the inspection pair is directly connected, pressing the button removes the track between them

## Execution Checklist
1. Confirm the inspection pair for the action (K1=AB)
2. Check if AB is present in the before state
   - Current tracks include AB → direct connection
3. Apply toggle operation:
   - Remove AB from the track list
4. Preserve all other tracks (AC, AD, AE, BC, BD, BE, CE)
5. Verify no other tracks are modified (button effects are limited to inspection pair track)

## Cautions
- Conflicting trajectory data shows occasional effects on unrelated tracks (e.g., K3 removing AD or adding AC)
- The same button may have different effects based on initial relationship (direct/indirect/disconnected)
- Always verify initial track existence before applying toggle

Current observations and environment feedback always override this skill.