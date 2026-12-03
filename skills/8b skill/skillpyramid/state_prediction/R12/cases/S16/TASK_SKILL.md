# Predict Track State Before Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the connectivity classification (direct/indirect/disconnected) of station pair AB before pressing K1, using the current track configuration.

## Possible Strategies
1. Analyze the current track configuration to identify direct connections
2. Check for alternative routes between stations
3. Apply the track-relationship-checker to classify the relationship

## Retrieved Lessons
- **state-prediction-r12-h12**: K1 toggles the direct track between A and B. If AB exists, pressing K1 removes it.
- **state-prediction-r12-h16**: Use track-relationship-checker to evaluate connectivity before and after track toggling.
- **state-prediction-r12-h09**: Direct connections are prioritized over indirect routes in classification.

## Execution Checklist
1. **Verify Track Presence**: Confirm AB is in the current tracks (it is).
2. **Check Alternative Routes**: 
   - A-E-B (AE + BE)
   - A-D-B (AD + BD)
   - A-E-D-B (AE + ED + BD)
3. **Classify Relationship**: 
   - Direct track AB exists → classification is **direct**
   - Indirect routes exist but are irrelevant due to direct connection

## Cautions
- Assumes track presence remains unchanged during analysis
- Direct connections override indirect routes in classification
- Requires accurate initial observation of track configuration

Current observations and environment feedback always override this skill.