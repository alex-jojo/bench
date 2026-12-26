# Track Edit Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB inspection pair) by applying relationship-based edits to the track configuration.

## Possible Strategies
1. Classify AB relationship state (direct/indirect/disconnected) using connectivity analysis
2. Apply K1-specific edit rules based on relationship classification
3. Maintain all tracks unchanged except the target edit

## Retrieved Lessons
- From state-prediction-r02-h03: When K1 is pressed and AB is directly connected, add CD to the track map
- From state-prediction-r02-h13: Relationship-based edit delegation pattern confirms AB relationship determines the edit
- From track-edit-based-on-relationship: Core rule table reference confirms consistent button-relationship mapping

## Execution Checklist
1. Verify AB relationship state:
   - Direct: AB track exists (present in current tracks)
   - Indirect: AB not directly connected but connected via other stations
   - Disconnected: No path between A and B

2. Apply K1-specific edit based on relationship:
   - Direct: Add CD track (as observed in trajectory H03, Step 6)
   - Indirect: Add AB track (as observed in trajectory H12, Step 5)
   - Disconnected: Remove CE track (as observed in trajectory H13, Step 4)

3. Preserve all other tracks unchanged

## Cautions
- Rule application assumes consistent button-relationship mapping as observed in training data
- Direct relationship detection requires confirming AB track presence in current state
- No rule table provided, so relies on observed patterns from retrieved skills
- Edge cases with multiple valid edits for same relationship are not handled

Current observations and environment feedback always override this skill.