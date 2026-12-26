# Valve Action Prediction for V3 (C-D HIGH)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of tanks A, B, C, D after opening valve V3 when the comparison between C and D is HIGH (C > D).

## Possible Strategies
1. Identify the valve's assigned tanks (C and D for V3)
2. Evaluate the comparison state (HIGH in this case)
3. Apply the predefined delta pattern for V3's HIGH state
4. Clamp negative values to zero

## Retrieved Lessons
- **valve-comparison-adjustment-pattern** defines the general framework for deterministic adjustments based on comparison states.
- **state-prediction-tk03-h03** shows that when V3 is opened with C > D (HIGH), C decreases by 1 while D remains unchanged.
- **state-prediction-tk03-h19** provides patterns for V3's EQUAL and LOW states, suggesting symmetry in adjustments for opposite comparison states.

## Execution Checklist
1. Confirm the valve is V3 and the comparison is HIGH (C > D)
2. Apply the observed rule from state-prediction-tk03-h03: 
   - Decrease C by 1
   - Leave D unchanged
   - Assume no changes to A and B (based on limited evidence)
3. Clamp any negative levels to zero
4. Return the updated levels [A, B, C-1, D]

## Cautions
- The observed rule for V3's HIGH state is derived from limited evidence in state-prediction-tk03-h03
- No explicit rules for A and B changes exist for V3's HIGH state
- If new evidence emerges, this prediction should be re-evaluated

Current observations and environment feedback always override this skill.