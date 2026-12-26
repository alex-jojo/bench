# Track State Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 button once, based on initial track configuration and relationship classification of inspection pair AB.

## Possible Strategies
1. Classify the relationship between A and B (direct/indirect/disconnected)
2. Apply rule-based edit for K1+relationship from observed patterns
3. Maintain all other tracks unchanged

## Retrieved Lessons
- When AB is direct (track AB exists), pressing K1 removes a track connected to A or B (e.g., AD in H02, H12)
- K1 edits target tracks connected to inspection pair stations (A or B) rather than the inspection pair track itself
- Same action may have different effects in different states (relationship classification is critical)

## Execution Checklist
1. Check if AB track exists (direct relationship)
   - Current tracks include AB → direct relationship
2. Apply K1 rule for direct AB relationship
   - Remove a track connected to A or B (e.g., AD)
3. Maintain all other tracks
   - Final tracks = initial tracks - AD

## Cautions
- Relationship classification depends on current track state
- Same action may have different effects in different states
- Must verify direct connection existence before applying edit
- Track removal target depends on map state and may vary (AD in examples, but other possibilities exist)

Current observations and environment feedback always override this skill.