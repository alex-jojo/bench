# Button Press Track Prediction and Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map state after pressing K2 and classifies the station pair CD's relationship before the press.

## Possible Strategies
1. Identify the track associated with K2 (CD)
2. Check current track presence (CD exists in initial state)
3. Determine toggle effect (removal of CD track)
4. Classify station pair relationship before the press

## Retrieved Lessons
- Use toggle logic to determine track presence/absence
- Direct connection exists if track is present
- Indirect connection requires alternative paths
- Disconnected means no path exists

## Execution Checklist
- Confirm K2 is assigned to CD track
- Verify CD track exists in initial state (yes)
- Determine toggle effect (CD will be removed)
- Classify CD relationship before press: direct (track exists)

## Cautions
- Assumes consistent button-to-track mapping
- No other tracks are modified
- Classification depends solely on pre-press state

Current observations and environment feedback always override this skill.