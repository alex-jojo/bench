# Predict Track Classification for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the connectivity classification (direct/indirect/disconnected) of station pair BE before pressing K3 button

## Possible Strategies
1. Check if BE track exists in current tracks
2. If not, verify indirect connections through other stations
3. Use relationship checker logic to classify connectivity

## Retrieved Lessons
- Leverage track-relationship-checker for connectivity analysis (state-prediction-r12-h16)
- Evaluate button effects on station relationships (state-prediction-r12-h15)
- Reuse connectivity analysis patterns (state-prediction-r12-h01)

## Execution Checklist
- Confirm current tracks: AB, AD, BC, BD, CE, DE
- Verify BE track absence
- Check indirect connections: B-D-E path exists
- Classify as indirect connection

## Cautions
- Assumes consistent button behavior for K3
- Requires accurate initial track observation
- Does not account for potential track changes during execution

Current observations and environment feedback always override this skill.