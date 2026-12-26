# Track Edit Prediction for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE) by evaluating the pre-press relationship between B and E and applying the corresponding rule-based edit.

## Possible Strategies
1. Classify the pre-press relationship of BE (direct, indirect, or disconnected)
2. Apply K3's rule for that relationship (from observed patterns in retrieved skills)
3. Return the modified track map with the specified edit

## Retrieved Lessons
- From **state-prediction-r02-h13**: When K3 is pressed and BE is disconnected, the button adds BE. When BE is indirectly connected (e.g., via C), the button adds DE.
- From **state-prediction-r02-h15**: For K3 (BE), if BE is direct, remove a track connected to E (e.g., AE). If BE is disconnected, add BE.
- From **state-prediction-r02-h18**: Button-press track modifications depend on inspection pair relationships, with K3's action targeting BE or connected tracks based on relationship type.

## Execution Checklist
1. **Classify BE relationship** in the initial state:
   - Direct: BE is present (as in current tracks: BE is listed)
   - Indirect: B-E connected via other stations (not applicable here)
   - Disconnected: No route between B and E (not applicable here)

2. **Apply K3's rule for direct BE**:
   - Based on **state-prediction-r02-h15**, when BE is direct, K3 removes a track connected to E (e.g., AE).

3. **Modify the track map**:
   - Current tracks: AB, AE, BC, BD, BE, CE, DE
   - After removing AE: AB, BC, BD, BE, CE, DE

## Cautions
- Assumes the rule "remove AE when BE is direct" is consistent with the current environment (as observed in state-prediction-r02-h15).
- Does not handle edge cases where multiple valid edits could apply (e.g., removing other E-connected tracks like CE or DE).
- Requires explicit rule definitions for each button-relationship combination (not all are fully tested in retrieved skills).

Current observations and environment feedback always override this skill.