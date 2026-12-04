# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after button presses, focusing on toggling the inspection pair track based on pre-press connectivity.

## Possible Strategies
1. Analyze pre-press connectivity of the inspection pair (direct/indirect/disconnected)
2. Apply toggle logic: add track if disconnected/indirect, remove if direct
3. Preserve all other tracks unchanged

## Retrieved Lessons
- The `button-toggle-inspection-pair-track` skill establishes the core logic of toggling based on connectivity state
- Trajectory H01 shows K2 adds CD when disconnected (as in this case)
- State preservation is critical - only the inspection pair's track is modified

## Execution Checklist
1. Verify current tracks: AC, AE, BC, BD, BE, CE, DE
2. Check inspection pair CD: 
   - No direct CD track present
   - Indirect path exists (C-B-D)
3. Apply toggle logic: Add CD track (since relationship is indirect)
4. Confirm no other tracks are modified

## Cautions
- Relationship classification (direct/indirect/disconnected) must be accurate before toggle decision
- Always preserve tracks not involved in the inspection pair
- Anomalies like unexpected track modifications should be noted but do not invalidate core toggle logic

Current observations and environment feedback always override this skill.