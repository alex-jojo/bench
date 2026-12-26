# Track Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map modifications based on button press and inspection pair relationships

## Possible Strategies
1. Identify the inspection pair for the action (K2 → CD)
2. Classify the pre-press relationship (direct/indirect/disconnected)
3. Apply rule-defined edit from retrieved skills
4. Calculate new track configuration

## Retrieved Lessons
- From state-prediction-r10-h13: When K2 (CD) is pressed and C-D are indirectly connected (via E), pressing K2 removes a track from the indirect path (e.g., DE)
- From state-prediction-r10-h17: For K2, when CD is disconnected, remove a track connected to D (like DE)
- From state-prediction-r10-h01: K2 actions depend on CD relationship state

## Execution Checklist
1. **Identify inspection pair**: K2 → CD
2. **Classify pre-press relationship**:
   - Direct: CD track exists
   - Indirect: C-D connected via other stations (C-E-D)
   - Disconnected: No path between C and D
3. **Determine edit operation**:
   - For indirect CD relationship: Remove track from indirect path (DE)
4. **Apply edit**:
   - Remove DE from current tracks: [AC, AE, BC, BD, BE, CE, DE] → [AC, AE, BC, BD, BE, CE]

## Cautions
- Requires explicit rule tables for deterministic edits
- Ambiguous without defined action-relationship mappings
- Assumes consistent button behavior across states
- Some rules show exceptions (e.g., K3 with direct relationship)
- Environment feedback should override this skill if conflicts arise

Current observations and environment feedback always override this skill.