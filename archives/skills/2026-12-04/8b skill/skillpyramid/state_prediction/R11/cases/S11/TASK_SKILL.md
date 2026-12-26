# Track State Prediction After K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state and classification of station pair AB after pressing K1, considering track toggling and connectivity analysis.

## Possible Strategies
1. Confirm AB track absence in current state (AC, AD, BC, BD, CD, CE, DE)
2. Apply K1 button press to add AB track (since it's absent)
3. Analyze new connectivity state for AB pair

## Retrieved Lessons
- **Track Toggle Logic**: K1 toggles AB track (state-prediction-r11-h17)
- **Classification Rules**: Direct = track exists (track-relationship-classification)
- **Connectivity Analysis**: Check for alternative paths through other tracks

## Execution Checklist
- **Pre-Press Check**: Verify AB not in [AC, AD, BC, BD, CD, CE, DE]
- **Track Toggle**: Apply K1 to add AB track
- **Post-Toggle Check**: 
  - Confirm AB is present
  - Check if alternative paths (A-C-B, A-D-B) exist
  - Classify as **direct** due to direct track presence

## Cautions
- Assumes K1 consistently toggles AB track
- Confirms no unintended track modifications
- Recognizes direct connection overrides indirect paths

Current observations and environment feedback always override this skill.