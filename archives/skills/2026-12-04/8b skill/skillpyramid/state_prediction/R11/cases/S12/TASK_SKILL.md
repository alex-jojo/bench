# Button Press Track Prediction and Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K2 and classify the station pair CD relationship based on the current track configuration before the press.

## Possible Strategies
1. Identify the track associated with K2 (CD)
2. Confirm CD's presence in the current track list
3. Determine toggle effect (removal of CD)
4. Classify CD's relationship before the press using direct/indirect/disconnected criteria

## Retrieved Lessons
- **track-relationship-classification**: Direct classification requires an existing track between stations
- **state-prediction-r11-h17**: Toggle operation affects only the inspection_pair track
- **state-prediction-r11-h08**: Track presence determines direct connection status

## Execution Checklist
- **Current Tracks**: AB, AC, AD, BD, BE, CD, CE, DE
- **Button Press**: K2 (CD)
- **Track State Before Press**: CD is present
- **Classification**: Direct (track exists between C and D)
- **Toggle Effect**: CD will be removed after pressing K2

## Cautions
- The classification is based on the state before the button press
- Track removal affects connectivity for other pairs
- Direct classification requires an existing track, not just potential paths

Current observations and environment feedback always override this skill.