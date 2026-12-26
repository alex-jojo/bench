# Valve Action Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening valve V3, given the initial levels and the comparison state between tanks C and D.

## Possible Strategies
1. Identify the valve's assigned tanks (C and D for V3).
2. Compare C and D levels to determine the state (LOW in this case).
3. Apply the predefined adjustment pattern for V3 in the LOW state.
4. Clamp any negative levels to zero.

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparisons`: V3 affects B when C-D is LOW.
- From `state-prediction-tk11-h08`: When V3 is opened and C < D (LOW), B increases by 1.
- From `state-prediction-tk11-h07`: Confirms V3 LOW state increases B by 1 with no other changes.
- From `state-prediction-tk11-h11`: V3 LOW state increases B by 1, with C and D unchanged.

## Execution Checklist
1. **Verify Valve Assignment**: Confirm V3 connects tanks C and D.
2. **Compare C and D**: 
   - Current levels: C=4, D=9 → State is LOW (C < D).
3. **Apply V3 Rule for LOW**:
   - B increases by 1 (from 10 → 11).
   - A, C, D remain unchanged.
4. **Clamp Levels**: All resulting levels are non-negative.

## Cautions
- Only B changes in V3 LOW state; other tanks remain unchanged.
- Ensure no assumptions about other tanks' changes are made.
- Always verify the comparison state before applying rules.

Current observations and environment feedback always override this skill.