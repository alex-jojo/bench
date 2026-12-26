# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration changes after pressing K2 button, based on the relationship between inspection pair CD

## Possible Strategies
1. Determine CD relationship (direct/indirect/disconnected) from current tracks
2. Apply K2's rule for that relationship (remove AD when direct, add CD when disconnected, etc.)
3. Update the track map by modifying only the target track

## Retrieved Lessons
- When CD is direct (track exists), K2 removes AD (observed in multiple trajectories)
- When CD is disconnected, K2 adds CD (observed in trajectory H05)
- When CD is indirect, K2 adds CD (observed in trajectory H15)
- The target track selection for K2 depends on the inspection pair's relationship state

## Execution Checklist
1. Check if CD track exists in current tracks (direct relationship)
   - Current tracks include CD: Yes
2. Apply K2's rule for direct CD relationship
   - Remove track AD from the map
3. Maintain all other tracks unchanged
   - Final tracks: AB, AC, BD, BE, CD, CE, DE

## Cautions
- Rules are based on observed patterns but not universally confirmed
- K2's target track selection (AD in this case) may depend on unstated criteria
- If CD relationship classification is incorrect, the prediction will fail
- No explicit rule table provided, relying on inferred patterns

Current observations and environment feedback always override this skill.