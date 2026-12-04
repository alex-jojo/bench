# Valve Action State Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
Evaluate the comparison state between valve-assigned tanks using the shared evaluator, then apply valve-specific delta rules for the observed comparison state. Clamp negative values to zero.

## Retrieved Lessons
- **state-prediction-tk07-h01** confirms that for V1 (A-B) EQUAL, A and B increase by 1 while D decreases by 1 (e.g., [7,7,8,10] → [8,8,8,9]).
- **valve-comparison-state-evaluator** provides the foundational logic for determining comparison states (HIGH/EQUAL/LOW) between assigned tanks.
- **state-prediction-tk07-h05** notes anomalies in V3 behavior but confirms V1 EQUAL rules align with increasing A/B and adjusting D.

## Execution Checklist
1. **Determine Comparison State**  
   - Use `valve-comparison-state-evaluator` to confirm A and B are EQUAL (as given in the task).

2. **Apply V1 EQUAL Rule**  
   - Increase A and B by 1 (from [3,3] → [4,4]).
   - Decrease D by 1 (from 9 → 8).
   - Leave C unchanged (remains 4).

3. **Clamp Negative Values**  
   - All resulting levels ([4,4,4,8]) are non-negative, so no adjustment needed.

4. **Return Final Levels**  
   - Output [4,4,4,8].

## Cautions
- Only applies to single-valve actions (V1, V2, or V3) with no concurrent operations.
- Rules for unobserved comparison states (e.g., V1 HIGH) are not assumed.
- Requires explicit comparison state input (EQUAL in this case).

Current observations and environment feedback always override this skill.