# Track Relationship Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship (direct/indirect/disconnected) between stations A and B before pressing K1, based on the current track configuration.

## Possible Strategies
1. Confirm the presence of the AB track in the current map state
2. Analyze connectivity between A and B using existing tracks
3. Apply the K1 button press to toggle the AB track
4. Classify the relationship based on pre-press track configuration

## Retrieved Lessons
- **toggle-inspection-pair-track**: Only affects the track directly specified by the inspection pair (AB for K1)
- **state-prediction-r07-h14**: Direct relationship exists if the track is present; indirect if connected via other tracks; disconnected if no route exists
- **state-prediction-r07-h01**: Pre-press relationship classification requires checking track presence before any modifications

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BC, BD, BE, DE
- **Inspection Pair**: AB (for K1)
- **Track Presence**: AB is explicitly present in the current state
- **Relationship Classification**: Direct (track exists between A and B)

## Cautions
- The classification is based on the pre-press state before any modifications
- Only the AB track is affected by the K1 button press
- Other tracks (AC, AD, AE, BC, BD, BE, DE) remain unchanged

Current observations and environment feedback always override this skill.