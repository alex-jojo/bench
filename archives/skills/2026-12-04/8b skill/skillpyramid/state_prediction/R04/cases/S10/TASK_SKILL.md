# Track State Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track state and relationship classification after pressing K2 by analyzing the current map state and button toggle logic.

## Possible Strategies
1. Confirm CD track existence in current state (inspect current tracks)
2. Determine K2's toggle action (add CD since it's absent)
3. Classify connection type before toggle using track connectivity analysis

## Retrieved Lessons
- **state-prediction-r04-h11** confirms K2 (CD) is classified as indirect in the initial state
- **button-toggle-with-classifier** establishes that K2 toggles CD track presence
- **track-relationship-classifier** validates indirect connections via alternative routes (e.g., C-B-D)

## Execution Checklist
1. **Verify Current Tracks**: Confirm CD is absent from [AC, AE, BC, BD, BE, CE, DE]
2. **Determine Toggle Action**: K2 adds CD track (since it's not present)
3. **Classify Pre-Toggle State**: 
   - No direct CD track
   - Indirect path exists via B (C-B-D)
4. **Predict Post-Toggle State**: CD track added, making connection direct

## Cautions
- Assumes consistent button behavior (K2 always toggles CD)
- Relies on accurate initial track observation
- Indirect paths require at least one alternative route (C-B-D in this case)

Current observations and environment feedback always override this skill.