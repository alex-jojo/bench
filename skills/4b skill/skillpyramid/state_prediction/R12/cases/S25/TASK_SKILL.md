# Predict Track Map K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict track map changes after pressing K3 (BE pair) based on pre-press station relationships.

## Possible Strategies
1. Analyze pre-press relationship of BE in empty track map.
2. Apply relationship-driven track edit (add track BE for disconnected pair).
3. Generate post-press track map state.

## Retrieved Lessons
- For disconnected pairs in empty maps: add track BE
- K3 press always targets BE pair
- Relationship-based edits: disconnected → add track

## Execution Checklist
1. Confirm initial track map is empty (before: [])
2. Determine BE relationship: disconnected (no tracks)
3. Apply add track BE edit (per relationship rules)
4. Verify final map contains track BE

## Cautions
- Cannot remove tracks from empty map
- Always verify edit matches current state
- K3 press consistently targets BE pair