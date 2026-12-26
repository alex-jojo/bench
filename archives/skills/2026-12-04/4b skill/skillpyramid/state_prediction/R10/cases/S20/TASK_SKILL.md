# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD pair) based on current track state and button logic.

## Possible Strategies
1. Check if CD is present in current tracks
2. Apply K2's predefined edit (add CD if not present)
3. Retain all existing tracks except CD

## Retrieved Lessons
- K2 toggles the track between C and D (state-prediction-r10-h14)
- Same-button-edit rule applies consistently (state-prediction-r10-h16)
- Track additions/removals affect connectivity classifications (state-prediction-r10-h10)

## Execution Checklist
1. Current tracks: AB, AC, AD, AE, BC, BD, CE, DE (CD not present)
2. Press K2 (CD pair): Add CD track
3. Final tracks: AB, AC, AD, AE, BC, BD, CE, DE, CD

## Cautions
- Same-button-edit rule applies consistently
- Track additions/removals affect connectivity classifications
- Current observations and environment feedback always override this skill