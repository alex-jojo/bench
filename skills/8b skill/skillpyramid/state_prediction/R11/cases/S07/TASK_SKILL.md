# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 (BE) by evaluating the pre-press relationship between B and E and applying the button's track edit.

## Possible Strategies
1. Analyze current tracks to determine the pre-press relationship between B and E.
2. Apply K3's edit rule based on the relationship classification.
3. Update the track map with the resulting track changes.

## Retrieved Lessons
- **state-prediction-r11-h18**: Classifies BE as indirect (connected via D) when no direct track exists but indirect paths exist.
- **state-prediction-r11-h09**: Toggles BE track when relationship is indirect (adds BE since it's absent).
- **state-prediction-r11-h04**: For K3, indirect relationship triggers BE addition.

## Execution Checklist
- **Current Tracks**: AC, AD, AE, BD, CE, DE
- **Inspection Pair**: BE
- **Relationship Check**: 
  - B connected to D (BD)
  - D connected to E (DE)
  - Indirect path exists (B-D-E)
  - No direct BE track
- **Edit Operation**: Add BE track (indirect relationship)
- **Resulting Tracks**: AC, AD, AE, BD, CE, DE, BE

## Cautions
- Ensure other tracks remain unchanged (AC, AD, AE, BD, CE, DE)
- Verify BE addition creates direct connection
- No indirect path modifications needed for K3 in this state

Current observations and environment feedback always override this skill.