# Predict Track Toggle After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway track toggling after pressing K2 (CD pair) on a 5-station map.

## Possible Strategies
1. Classify CD pair's connectivity state (direct/indirect/disconnected) before pressing K2.
2. Apply K2's toggle operation based on the inspection pair (CD).
3. Compute final track configuration by adding/removing CD and resolving conflicts with retrieved skill patterns.

## Retrieved Lessons
- **state-prediction-r06-h02**: K2 adds BC and CD in some contexts, but this may depend on state.
- **state-prediction-r06-h17**: Buttons toggle the inspection pair's track (CD for K2) when absent.
- **state-prediction-r06-h18**: K2 toggles CD directly when it's the inspection pair.

## Execution Checklist
1. **Classify CD Pair Before Press**:
   - Check if CD exists (direct).
   - If not, check for indirect connectivity (C-B-D or C-E-D).
   - If no connection, classify as disconnected.

2. **Apply K2 Toggle**:
   - If CD is absent, add it.
   - If CD is present, remove it.
   - Consider retrieved skill patterns: some instances show K2 adding BC/DE alongside CD, but this is inconsistent.

3. **Generate Final Track List**:
   - Start with initial tracks: AB, AC, BC, BD, CE, DE.
   - Add/remove CD based on toggle.
   - Verify against retrieved skill examples (e.g., H02 adds CD, H18 toggles CD directly).

## Cautions
- K2's effect may vary between instances (e.g., adds BC/DE in some cases).
- Classification depends on current connectivity state (e.g., indirect via B or E).
- Prioritize the inspection pair (CD) toggle unless contradicted by explicit state rules.

Current observations and environment feedback always override this skill.