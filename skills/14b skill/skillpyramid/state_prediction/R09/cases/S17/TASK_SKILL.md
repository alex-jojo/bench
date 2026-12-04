# Track Toggle Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press by toggling the inspection pair's track based on its pre-press relationship status (direct, indirect, or disconnected).

## Possible Strategies
1. Analyze the current track configuration to determine the relationship status of the inspection pair (AB for K1)
2. Apply the toggle rule: remove track if direct, add track if indirect/disconnected
3. Preserve all other tracks unchanged

## Retrieved Lessons
- The core rule from "button-press-track-toggle-based-on-relationship" establishes that buttons toggle tracks between their inspection pairs based on pre-press connectivity status
- "state-prediction-r09-h15" confirms K1 toggles AB track when present
- "state-prediction-r09-h12" shows K1 can have side effects but the primary rule remains consistent

## Execution Checklist
1. Determine the relationship status of AB in the before state:
   - Direct: AB track exists (confirmed in initial observation)
2. Apply toggle operation for K1:
   - Remove AB track (since relationship is direct)
3. Maintain all other tracks (AC, AD, AE, BC, BD, BE, CE) unchanged

## Cautions
- Same button may have different effects in different states (though the relationship-based rule remains consistent)
- Verify pre-press relationship before applying toggle
- Some trajectories show potential side effects, but the primary rule remains to toggle the inspection pair's track

Current observations and environment feedback always override this skill.