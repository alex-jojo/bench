# Track Modification Prediction for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing K3 when the initial state has no tracks, based on the relationship between stations B and E.

## Possible Strategies
1. Classify the pre-press relationship between B and E
2. Apply K3's rule for disconnected pairs (add a connecting track)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r03-h02: Button press effects depend on inspection pair's relationship state
- From track-modification-abstract-r03: Disconnected pairs trigger track addition between inspection stations
- From button-track-edit-logic-r03: Specific track additions vary but follow relationship-based logic

## Execution Checklist
1. Confirm initial tracks are empty (as per observation)
2. Determine B-E relationship: 
   - No direct track
   - No indirect path through other stations
   - Classified as "disconnected"
3. Apply K3 rule for disconnected BE pairs:
   - Add a track connecting B or E to another station
   - Based on multiple trajectories (H05, H15, H09), this results in adding **DE**
4. Verify no other tracks are modified (initial state has none)

## Cautions
- Rule table not explicitly provided - relying on consistent patterns from multiple trajectories
- Track selection (DE in this case) depends on network state and may vary in different contexts
- Always verify pre-press relationship before applying modification

Current observations and environment feedback always override this skill.