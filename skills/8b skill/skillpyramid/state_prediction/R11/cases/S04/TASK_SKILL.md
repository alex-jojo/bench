# Button Press Track Prediction and Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map state after pressing K2 and classifies the relationship between stations C and D before the press.

## Possible Strategies
1. Identify K2's assigned pair (CD) from inspection_pairs
2. Check current track state for CD (present in initial observation)
3. Determine toggle effect: removing CD since it exists
4. Analyze connectivity before press using existing tracks

## Retrieved Lessons
- **track-relationship-classification**: Direct connection exists if track is present
- **state-prediction-r11-h17**: Toggle operation only affects inspection pair track
- **state-prediction-r11-h13**: Classification depends on pre-press state

## Execution Checklist
- Confirm CD track exists in current state (yes)
- Verify no other paths between C/D exist (AC/AD/BD/BE/DE don't connect C-D without CD)
- Classify as direct before press
- Predict removal of CD track after press
- Confirm post-press state would be disconnected

## Cautions
- Ensure classification is based on pre-press state
- Verify no indirect paths exist through other tracks
- Only modify CD track as per inspection_pairs

Current observations and environment feedback always override this skill.