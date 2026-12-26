# Track Toggle Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2, which toggles the CD track, and classify the CD relationship in the pre-press state.

## Possible Strategies
1. Identify the inspection pair for K2 (CD)
2. Check if CD is present in the initial state
3. Toggle CD's presence (remove if present, add if absent)
4. Leave all other tracks unchanged
5. Classify the CD relationship as "direct" if present before the press

## Retrieved Lessons
- The track-toggle-inspection-pair skill confirms K2 exclusively toggles the CD track (L0 foundation)
- State-prediction-r11-h17 validates K2 reliably toggles CD without affecting other tracks
- State-prediction-r11-h15 notes potential anomalies but emphasizes CD toggle consistency for K2

## Execution Checklist
1. Confirm initial tracks include CD (present in given before state)
2. Execute toggle: remove CD from the track list
3. Verify no other tracks are modified (AB, AC, AD, AE, BD, CE remain)
4. Classify CD relationship as "direct" for the pre-press state

## Cautions
- Only CD should be toggled; no other tracks should change
- Verify initial state matches observation (CD present)
- Ensure classification refers to pre-press state only

Current observations and environment feedback always override this skill.