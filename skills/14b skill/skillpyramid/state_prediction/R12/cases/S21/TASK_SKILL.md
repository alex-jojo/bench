# Predict Track Edit for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1, based on the pre-press relationship classification of AB (direct/indirect/disconnected).

## Possible Strategies
1. **Classify AB relationship** in the initial state:
   - Direct: AB track exists
   - Indirect: No AB track but A and B are connected through other stations
   - Disconnected: No route between A and B

2. **Apply K1's rule** based on the relationship:
   - *Direct*: Remove BE (based on state-prediction-r12-h02 and h12 evidence)
   - *Indirect*: Add AB (based on state-prediction-r12-h12 and h02 evidence)
   - *Disconnected*: Add AE (based on state-prediction-r12-h12 and h02 evidence)

3. **Update the track map** by applying the edit while preserving all other tracks.

## Retrieved Lessons
- **state-prediction-r12-h12**: K1's edit depends on AB's pre-press relationship. For indirect, add AB; for disconnected, add AE.
- **state-prediction-r12-h02**: When AB is direct, remove BE (evidenced in step 3).
- **state-prediction-r12-h11**: Conflicting evidence suggests removing AB when direct, but this is less consistent with other trajectories.

## Execution Checklist
1. **Confirm AB relationship**:
   - Check if AB is present in the initial tracks (direct).
   - If AB is absent, check if A and B are connected via other stations (indirect).
   - If no connection exists (even via other stations), classify as disconnected.

2. **Determine K1's edit**:
   - For **direct** AB: Remove BE from the track map.
   - For **indirect** AB: Add AB to the track map.
   - For **disconnected** AB: Add AE to the track map.

3. **Apply the edit**:
   - Modify the track map by adding/removing the specified track.
   - Ensure all other tracks remain unchanged.

## Cautions
- **Rule consistency**: The direct case for K1 has conflicting evidence (removing BE vs. removing AB). This skill assumes the most consistent rule (removing BE) based on multiple trajectories.
- **Environment feedback**: Always verify the edit against the environment's actual behavior if available.
- **Unresolved cases**: If AB is indirect or disconnected, ensure the addition of AB or AE is correctly applied.

Current observations and environment feedback always override this skill.