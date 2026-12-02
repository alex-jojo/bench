# Track State Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines the relationship between station pairs (direct, indirect, or disconnected) before pressing button K2 by analyzing the current track configuration.

## Possible Strategies
1. Verify the presence of the CD track in the current configuration
2. Check for alternative indirect routes between C and D using existing tracks
3. Apply the track-relationship-classifier to determine the classification

## Retrieved Lessons
- **state-prediction-r04-h11** confirms K2 (CD) classification depends on initial map state
- **button-toggle-with-classifier** requires pre-button classification using inspection pairs
- **track-relationship-classifier** categorizes relationships as direct/indirect/disconnected

## Execution Checklist
- **Current Tracks**: AB, AC, AD, BD, BE, CD, CE
- **Inspection Pair**: K2 → CD
- **Direct Check**: CD track is explicitly present in the current configuration
- **Indirect Path**: No alternative routes exist between C and D (no connections through other stations)
- **Classification**: Direct (track exists between C and D)

## Cautions
- Assumes the same button relationship always applies (K2 consistently toggles CD)
- Requires accurate verification of track presence/absence in the initial state
- Does not account for potential indirect connections through other stations

Current observations and environment feedback always override this skill.