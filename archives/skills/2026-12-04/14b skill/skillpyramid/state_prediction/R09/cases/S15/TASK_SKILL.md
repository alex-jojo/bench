# Track Toggle Prediction for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE pair) and classify the BE relationship state before the press

## Possible Strategies
1. Check if BE track exists in the current map (direct relationship)
2. Toggle BE track based on its pre-press state (remove if present, add if absent)
3. Maintain all other tracks unchanged
4. Classify relationship as direct/indirect/disconnected before toggle

## Retrieved Lessons
- Button presses toggle inspection pair tracks based on pre-press connectivity status (button-press-track-toggle-based-on-relationship)
- K3 toggles BE track when present (state-prediction-r09-h10)
- Direct relationships result in track removal (state-prediction-r09-h15)

## Execution Checklist
1. Verify current tracks: AB, AD, AE, BC, BD, BE, CD
2. Check BE relationship state:
   - BE track is present → direct relationship
3. Apply toggle operation:
   - Remove BE track (direct → disconnected)
4. Maintain all other tracks unchanged
5. Final track map: AB, AD, AE, BC, BD, CD
6. Classify pre-press relationship as "direct"

## Cautions
- Only BE track should be modified; all other tracks remain unchanged
- Do not assume button behavior without checking pre-press connectivity
- Verify that BE was present before applying removal

Current observations and environment feedback always override this skill.