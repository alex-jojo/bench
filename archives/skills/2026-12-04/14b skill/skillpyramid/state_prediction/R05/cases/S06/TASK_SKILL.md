# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press, focusing on inspection pair CD (K2) and its relationship state.

## Possible Strategies
1. Identify inspection pair CD for K2
2. Classify relationship state between C and D (indirect in this case)
3. Apply toggle logic: add CD track if indirect (based on observed patterns in retrieved skills)

## Retrieved Lessons
- From state-prediction-r05-h01: Button press effects depend on relationship state (direct → remove, indirect/disconnected → add)
- From toggle-inspection-pair-track: Core logic for track toggling based on relationship classification
- From state-prediction-r05-h07: Edge case handling for K3 (BE) but similar logic applies to K2 (CD)

## Execution Checklist
1. Verify current tracks: AB, AC, AE, BD, CE, DE
2. Check connectivity between C and D:
   - No direct CD track
   - Indirect paths exist (C-A-B-D and C-E-D)
3. Classify relationship as "indirect"
4. Apply toggle: Add CD track (since indirect relationship)
5. Maintain all other tracks unchanged

## Cautions
- Indirect relationship handling shows inconsistent behavior in some cases (e.g., H01 step 2)
- Environment feedback always overrides precomputed assumptions
- Verify connectivity paths carefully before applying toggle logic

Current observations and environment feedback always override this skill.