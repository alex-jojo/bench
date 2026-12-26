# Track State Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity state (direct/indirect/disconnected) of the inspection pair BE before pressing K3, considering track toggles and existing connections.

## Possible Strategies
1. Verify initial track presence for inspection pair BE using current map state
2. Determine K3's toggle effect (remove BE since it's already present)
3. Classify connectivity state before press using track-relationship-checker

## Retrieved Lessons
- **Track Toggle Logic**: K3 toggles BE track (state-prediction-r12-h12)
- **Connectivity Analysis**: Use track-relationship-checker to evaluate direct/indirect/disconnected states (state-prediction-r12-h01)
- **Pre-Press Classification**: Evaluate state before any changes (state-prediction-r12-h15)

## Execution Checklist
1. **Verify Initial Track Presence**: Confirm BE is in current tracks (yes, present)
2. **Determine Toggle Effect**: K3 will remove BE track
3. **Classify Pre-Press State**: 
   - Check if BE track exists (yes)
   - Confirm no alternative routes (existing tracks include BD and DE, but BE is direct)
   - Classification: **direct**

## Cautions
- Button effects depend on current track state; ensure inspection pair matches button assignment
- Direct track presence overrides indirect routes in classification
- Verify all tracks in current state before applying toggles

Current observations and environment feedback always override this skill.