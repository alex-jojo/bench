# Track State Prediction for K2 Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the connectivity state of station pair CD before pressing K2 by analyzing direct track presence and alternative pathways.

## Possible Strategies
1. Confirm CD track existence in current state (direct connection)
2. Evaluate indirect connections through other stations (AC/AD/CE/DE/BE/BD)
3. Classify relationship type (direct/indirect/disconnected) pre-toggling
4. Predict post-toggling state based on removal impact

## Retrieved Lessons
- **state-prediction-r04-h11** confirms K2 (CD) is classified as indirect in some contexts, but this depends on track presence
- **button-toggle-with-classifier** requires pre-button classification using track-relationship-classifier
- **track-relationship-classifier** categorizes direct connections when tracks exist

## Execution Checklist
1. **Verify Track Presence**: Confirm CD is in current tracks (AB, AC, AD, BD, BE, CD, CE, DE)
2. **Direct Connection Check**: CD track exists → direct classification
3. **Indirect Path Analysis**: Check alternative routes (e.g., C-A-D, C-E-D, C-B-D)
4. **Classification Decision**: Direct track presence overrides indirect paths

## Cautions
- Assumes no hidden tracks beyond initial observation
- Direct track presence always overrides indirect connections
- K2 press will remove CD track, changing classification to disconnected

Current observations and environment feedback always override this skill.