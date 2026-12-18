# Track Relationship Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the pre-press relationship classification (direct/indirect/disconnected) for inspection pair CD before pressing K2, and determine the resulting track configuration after the button press.

## Possible Strategies
1. Confirm current track presence using the provided track list
2. Apply the track-presence-connectivity-check to classify the relationship
3. Apply the K2 button press effect (toggle CD track)
4. Predict the resulting track configuration and connectivity

## Retrieved Lessons
- **state-prediction-r06-h04**: Confirms that CD's pre-press relationship is determined by track presence and connectivity
- **state-prediction-r06-h13**: Establishes that K2 toggles CD track presence
- **state-prediction-r06-h20**: Emphasizes that relationship classification depends on track presence

## Execution Checklist
- **Current Tracks**: AB, AC, AD, BD, BE, CD, CE, DE
- **Inspection Pair**: CD
- **Pre-Press Check**: 
  - CD track is present (direct connection)
  - AC/AD tracks are present but do not affect CD's direct relationship
- **Button Press Effect**: 
  - K2 toggles CD track (remove since it's present)
- **Post-Press Tracks**: 
  - All current tracks except CD
  - Remaining tracks: AB, AC, AD, BD, BE, CE, DE

## Cautions
- Assumes K2 always toggles CD track as per inspection pair definition
- Confirms CD's direct relationship before press due to existing track
- Verifies that removal of CD will create an indirect path via AC/AD

Current observations and environment feedback always override this skill.