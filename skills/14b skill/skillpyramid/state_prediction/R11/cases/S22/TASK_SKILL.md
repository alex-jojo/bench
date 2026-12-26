# Track Prediction for K3 Press (BE Inspection Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for button press effects on a track map with five stations (A-E), focusing on K3 (BE inspection pair)

## Possible Strategies
1. Determine the pre-press relationship of BE (direct/indirect/disconnected)
2. Apply the rule-defined edit for K3 based on that relationship
3. Compute the new track configuration by applying the edit to the current track map

## Retrieved Lessons
- From state-prediction-r11-h15: When BE is direct, pressing K3 adds a track connected to E (e.g., AC in trajectory H15, step 7)
- From state-prediction-r11-h11: When BE is direct, pressing K3 adds AC (observed in step 6)
- From state-prediction-r11-h04: When BE is direct, pressing K3 adds AC (observed in step 5)

## Execution Checklist
1. Check if BE is direct (track BE exists)
   - Current tracks include BE → direct relationship
2. Identify the edit operation for K3 with direct BE relationship
   - Add a track connected to A or E (specifically AC based on observed patterns)
3. Apply the edit to the current track map
   - Add AC to the existing tracks [AB, AE, BC, BD, BE, CE, DE]

## Cautions
- The same action can have different effects in different states
- Rules for K3 when BE is direct are based on limited observations (H15, H11, H04)
- Always verify the pre-press relationship before applying rules
- The exact target track (AC) may vary depending on the current map state

Current observations and environment feedback always override this skill.