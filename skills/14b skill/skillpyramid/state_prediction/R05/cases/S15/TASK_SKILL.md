# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press that toggles the inspection pair's track

## Possible Strategies
1. Identify the inspection pair for the pressed button
2. Check if the pair's track exists in the current state
3. Toggle the track's presence (remove if present, add if absent)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- Button press effects follow a toggle pattern: direct connections are removed, disconnected/indirect connections get a connecting track added
- For K3 (BE) when B-E are directly connected, BE should be removed
- Edge cases exist where tracks not in the inspection pair may be modified, but these require explicit validation

## Execution Checklist
1. Confirm the button press corresponds to the correct inspection pair (K3 → BE)
2. Check if BE exists in the current track list (yes: ["AB", "AD", "AE", "BC", "BD", "BE", "CD"])
3. Apply toggle logic: remove BE since it's a direct connection
4. Maintain all other tracks unchanged
5. Verify the resulting track list excludes BE but retains all other tracks

## Cautions
- Same button may have different effects based on initial state
- Ensure only the inspection pair's track is modified
- Verify track existence before toggling
- Edge cases may involve adding intermediate tracks (e.g., CE for disconnected BE), but this doesn't apply here

Current observations and environment feedback always override this skill.