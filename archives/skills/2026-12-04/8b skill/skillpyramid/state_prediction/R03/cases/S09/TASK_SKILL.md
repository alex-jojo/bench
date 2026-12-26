# Predict Track Connection After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity classification (direct/indirect/disconnected) for station pair BE after pressing button K3, considering the current track state and track toggle rules.

## Possible Strategies
1. Confirm K3 is assigned to track BE via inspection_pairs
2. Analyze current track state to determine BE's presence/absence
3. Apply track toggle operation for K3 button press
4. Evaluate connectivity classification based on updated track state

## Retrieved Lessons
- **state-prediction-r03-h02**: K3 toggles BE track. If BE is absent before press, adding it creates a direct connection.
- **state-prediction-r03-h17**: Direct classification applies when BE track is present. Disconnected only if no indirect paths exist.
- **state-prediction-r03-h18**: Connectivity depends on direct track presence or alternative paths (e.g., B→C→E via BC and CE).

## Execution Checklist
- **Current Tracks**: AB, AD, BC, BD, CE, DE (BE is absent)
- **Button Press**: K3 toggles BE track (adds BE since it's absent)
- **Post-Toggle Tracks**: AB, AD, BC, BD, CE, DE, BE
- **Connectivity Check**:
  - Direct: BE track exists (confirmed)
  - Indirect: B→C→E (BC and CE present) would create alternative path, but direct track takes precedence
  - Disconnected: Only if no tracks exist, which is not the case

## Cautions
- Track toggle is deterministic: absence → presence for BE
- Direct connection overrides indirect paths in classification
- Ensure no unintended track modifications outside inspection_pairs (BE only)
- Verify classification aligns with updated track state showing BE presence

Current observations and environment feedback always override this skill.