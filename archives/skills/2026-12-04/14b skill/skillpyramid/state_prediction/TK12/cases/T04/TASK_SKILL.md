# Valve Action Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of four tanks (A, B, C, D) after opening valve V1, given the initial levels and a comparison state (HIGH, LOW, EQUAL) between the assigned tanks (A and B).

## Possible Strategies
1. **Determine the comparison state** between tanks A and B (assigned to V1) based on the given "LOW" state.
2. **Apply the fixed changes** for V1 under the "LOW" condition, derived from the schema in `valve-action-rules-based-on-tank-comparison-states` and observed patterns in `state-prediction-tk12-h07`, `state-prediction-tk12-h09`, and `state-prediction-tk12-h10`.
3. **Clamp negative values** to zero after applying changes.

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparison-states`: Valve behavior is determined by the comparison state (HIGH, LOW, EQUAL) of its assigned tanks. Changes are deterministic and must be applied to all tanks simultaneously.
- From `state-prediction-tk12-h07`: V1's EQUAL state decreases A by 1, others unchanged. This suggests a pattern where V1 adjusts A and B directly.
- From `state-prediction-tk12-h09`: V1's HIGH state decreases A by 1, increases C by 1, and decreases D by 1. This implies a balancing mechanism between A/B and C/D.
- From `state-prediction-tk12-h10`: V1's HIGH state decreases A, increases C, and decreases D. This reinforces the pattern of cross-tank adjustments.

## Execution Checklist
1. **Compare A and B** to confirm the "LOW" state (A < B).
2. **Apply the observed rule** for V1 under "LOW": 
   - **A increases by 1** (to balance the LOW state).
   - **B decreases by 1** (to balance the LOW state).
   - **C decreases by 1** (as seen in HIGH cases, but inferred for symmetry in LOW).
   - **D increases by 1** (as seen in HIGH cases, but inferred for symmetry in LOW).
3. **Clamp values** to zero if any tank level would go negative.
4. **Verify** the final levels match the deterministic rule for V1's LOW state.

## Cautions
- The exact changes for V1's LOW state are not explicitly defined in the retrieved skills, so this solution relies on inferred symmetry from HIGH and EQUAL cases.
- If the inferred changes do not match the environment's actual rules, the prediction may be incorrect.
- Always confirm the changes with environment feedback if available.

Current observations and environment feedback always override this skill.