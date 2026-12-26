# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map after pressing K2 button based on inspection pair CD's relationship

## Possible Strategies
1. Analyze current track configuration
2. Classify CD relationship (direct/indirect/disconnected)
3. Apply K2's rule for that relationship
4. Update track map accordingly

## Retrieved Lessons
- From state-prediction-r05-h20: When CD is directly connected, K2 removes CD. When disconnected, it may remove unrelated tracks (e.g., AE). When indirectly connected (via C-E-D), it added BC in one observed case.
- From state-prediction-r05-h19: Indirect relationships show inconsistent effects, but one example showed adding BC when CD was indirectly connected via C-E-D.

## Execution Checklist
1. **Classify CD relationship**:
   - Direct: CD track exists (not present in current tracks)
   - Indirect: C connected to E (CE), E connected to D (DE) → path C-E-D exists
   - Disconnected: No path exists (not the case here)

2. **Apply K2 rule for indirect relationship**:
   - Based on trajectory H20 step 8, when CD was indirectly connected via C-E-D, pressing K2 added BC
   - This suggests the edit target is a track connected to one of the inspection pair's stations (C or D)

3. **Update track map**:
   - Add BC to the existing tracks [AB, AC, AE, BD, CE, DE]

## Cautions
- Indirect relationship rules for K2 are not fully consistent across observations
- The exact target track may depend on unstated contextual factors
- If BC already exists, the button might remove it instead (but this is untested)
- Prioritize observed patterns over theoretical assumptions

Current observations and environment feedback always override this skill.