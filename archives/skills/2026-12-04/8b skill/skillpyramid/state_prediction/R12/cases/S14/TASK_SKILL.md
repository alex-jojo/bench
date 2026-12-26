# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity state (direct/indirect/disconnected) of the inspection pair BE before pressing K3, considering the current track configuration and toggle effect.

## Possible Strategies
1. Verify current track existence for inspection pair BE
2. Determine toggle effect of K3 button press (removes BE)
3. Classify connectivity state before press using track-relationship-checker

## Retrieved Lessons
- **state-prediction-r12-h12**: K3 toggles BE track (remove if present)
- **state-prediction-r12-h01**: Use track-relationship-checker to classify connectivity
- **state-prediction-r12-h16**: Predict state changes by evaluating pre-press connectivity

## Execution Checklist
- **Current Tracks**: AB, AC, AE, BC, BD, BE, CD
- **Inspection Pair**: BE (K3)
- **Toggle Effect**: Remove BE track
- **Pre-Press Check**: 
  - BE track exists → direct connection
  - Verify indirect routes: B-A-E exists (AB + AE)
  - Classification: direct (track exists despite indirect routes)
- **Post-Press Check** (for verification):
  - BE removed → check B-E connectivity via B-A-E (indirect)

## Cautions
- Assume K3 always removes BE track
- Verify indirect routes exist in current state
- Classification is based on pre-press track configuration
- Discrepancies in trajectory data may affect reliability

Current observations and environment feedback always override this skill.