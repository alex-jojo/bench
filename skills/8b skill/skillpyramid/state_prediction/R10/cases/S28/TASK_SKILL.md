# K2 Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K2 (CD inspection pair) using track presence checks and toggle rules.

## Possible Strategies
1. Check initial track presence for CD using track-presence-check
2. Classify relationship as disconnected (CD not in initial tracks)
3. Apply K2 toggle rule (add CD since disconnected)
4. Predict resulting track map with CD added

## Retrieved Lessons
- track-presence-check: CD is not in initial tracks ["AB", "AD", "AE", "BC", "BD", "BE", "CE", "DE"]
- state-prediction-r10-h16: K2 (CD) adds track if disconnected
- track-toggle-r10-h04: Toggle CD based on presence check

## Execution Checklist
- Confirm initial tracks lack CD (disconnected)
- Apply K2 rule: add CD track
- Update map state with CD added

## Cautions
- Assumes consistent button behavior across states
- Requires accurate initial track presence verification
- Does not handle indirect connections or dynamic changes beyond single button press

Current observations and environment feedback always override this skill.