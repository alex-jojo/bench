# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map configuration after pressing a button (K3) by analyzing the inspection pair relationship (BE) and applying toggle rules based on track presence.

## Possible Strategies
1. Check if the inspection pair track (BE) exists in the current map state
2. Classify the pre-press relationship as "direct" (track present) or "disconnected" (track absent)
3. Apply toggle rule for K3: remove BE if direct, add BE if disconnected
4. Update the track map by removing BE

## Retrieved Lessons
- From track-toggle-via-inspection-pairs: Toggle logic depends on pre-press relationship classification
- From state-prediction-r10-h08: K3 toggles BE based on direct/disconnected classification
- From track-toggle-r10-h04: K3 removes BE if direct, adds BE if disconnected

## Execution Checklist
- Verify current tracks include BE (yes, BE is present)
- Classify BE as "direct" connection (track exists)
- Apply K3 rule: remove BE track
- Update track map by removing BE
- Confirm final tracks: AB, AE, BC, BD, CD, CE, DE

## Cautions
- Ensure no indirect connections affect BE's classification
- Verify toggle operation only affects the inspection pair's target track
- Confirm no other tracks are modified beyond the specified edit

Current observations and environment feedback always override this skill.