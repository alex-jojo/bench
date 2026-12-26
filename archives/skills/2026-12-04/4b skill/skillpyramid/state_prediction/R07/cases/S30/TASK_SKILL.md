# Track Toggle Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after toggling the BE pair with K3 button press, and classify the BE pair's connectivity state before the toggle.

## Possible Strategies
1. Identify the inspection pair (BE) associated with K3.
2. Check if the BE track exists in the current map (it does).
3. Toggle the BE track (remove it).
4. Analyze the updated map to determine connectivity for BE.

## Retrieved Lessons
- **state-prediction-r07-h17**: Track toggle logic for inspection pairs (K3 toggles BE).
- **state-prediction-r07-h12**: Connectivity classification (direct/indirect/disconnected) based on track presence.
- **state-prediction-r07-h16**: Pair state prediction using track toggle mechanics.

## Execution Checklist
- **Current Track Map**: AB, AE, BC, BD, BE, CD, CE, DE.
- **Button Press**: K3 (toggles BE track).
- **Track Toggle**: BE is present → remove it.
- **Updated Track Map**: AB, AE, BC, BD, CD, CE, DE.
- **Connectivity Classification**: 
   - **Before Toggle**: BE has a direct track (present).
   - **After Toggle**: BE is disconnected (no direct track, no indirect path).

## Cautions
- Button press always toggles the same track (BE for K3).
- State-dependent effects may alter outcomes (e.g., BE removal affects connectivity).
- Verify track existence before toggle to ensure correct action.
- Current observations override skill logic; adapt to environment feedback.