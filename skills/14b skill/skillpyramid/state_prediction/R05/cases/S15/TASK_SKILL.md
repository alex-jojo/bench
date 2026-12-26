# Track Map Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after pressing K3 button, based on inspection pair BE relationship

## Possible Strategies
1. Determine pre-press relationship of BE (direct/indirect/disconnected)
2. Apply rule-based edit for K3 based on relationship classification
3. Preserve all tracks except the edited one

## Retrieved Lessons
- From state-prediction-r05-h05: K3 removes BE when direct, adds BE when disconnected
- From state-prediction-r05-h20: K3 removes BE when direct (confirmed in step 1 of H20)
- From state-prediction-r05-h19: K3 removes BE when direct (though step 3 showed inconsistent removal of BD, this appears to be an exception)

## Execution Checklist
1. Check if BE exists in current tracks (direct connection)
   - Current tracks include BE → direct relationship
2. Apply K3 rule for direct relationship
   - Remove BE track (per rules in h05, h20, and h19)
3. Maintain all other tracks unchanged
   - Final tracks: AB, AD, AE, BC, BD, CD

## Cautions
- Inconsistent behavior observed in some trajectories (e.g., K3 removing BD instead of BE when direct)
- Requires explicit rule table for action-relationship mappings which is not provided
- Assumes consistent edit behavior for same action/relationship pairs

Current observations and environment feedback always override this skill.