# Track Edit Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD inspection pair) by evaluating CD's pre-press relationship and applying the corresponding rule

## Possible Strategies
1. Analyze current tracks for CD connectivity
2. Classify CD's relationship (direct/indirect/disconnected)
3. Apply K2's rule for that relationship (from retrieved skill state-prediction-r02-h13)
4. Return modified track list

## Retrieved Lessons
- From state-prediction-r02-h13: When K2 is pressed and CD is indirectly connected (connected via E), the button removes AD
- From state-prediction-r02-h03: K2's indirect relationship rule consistently removes AD
- From state-prediction-r02-h18: Relationship evaluation must precede track modification

## Execution Checklist
1. Check current tracks: AB, AC, AD, BC, BD, CE, DE
2. Determine CD relationship:
   - No direct CD track
   - C connected to A, B, E
   - D connected to A, B, E
   - Indirect connection via A/B/E
3. Apply rule for K2 with indirect CD relationship: Remove AD
4. Update track list by removing AD

## Cautions
- Assumes consistent button behavior across states
- Requires explicit rule table for action-relationship mappings
- Does not handle edge cases with multiple valid edits

Current observations and environment feedback always override this skill.