# Valve Effects Based on Low Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a valve when the pre-opening comparison between its assigned tanks is LOW.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A and B, V2: B and C, V3: C and D).
2. Evaluate the pre-opening comparison (LOW indicates the left tank level is less than the right).
3. Apply the fixed four-tank change for the valve based on the comparison.
4. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **valve-effects-based-on-tank-comparisons**: Valve effects depend on comparisons between assigned tanks, with changes applied simultaneously.
- **state-prediction-tk10-h13**: Specific valve effects for HIGH comparisons (e.g., V1: [ +1, 0, -1, +1 ]).
- **state-prediction-tk10-h12**: Comparison-to-effect mapping for V1 (LOW: B increases by 1).

## Execution Checklist
- **Identify valve**: V1 is assigned to tanks A and B.
- **Compare tanks**: A (4) < B (6) → LOW comparison.
- **Apply effect**: For V1 with LOW comparison, B increases by 1, A remains unchanged. C and D remain unchanged based on valve assignment.
- **Clamp values**: All levels are non-negative, so no clamping is needed.

## Cautions
- Assumes the comparison is accurate and the valve effect is fixed as per retrieved skills.
- If environment feedback contradicts expected effects, adjust the strategy.
- No evidence for other comparison outcomes (EQUAL, HIGH) in this scenario.

Current observations and environment feedback always override this skill.