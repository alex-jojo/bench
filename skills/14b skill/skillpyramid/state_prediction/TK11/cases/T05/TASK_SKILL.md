# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3), given the initial levels and the comparison state (HIGH, EQUAL, LOW) between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A-B, V2: B-C, V3: C-D).
2. Compare the assigned tanks to determine the comparison state (HIGH, EQUAL, LOW).
3. Apply the predefined adjustment pattern for the valve and comparison state.
4. Clamp any negative levels to zero after applying changes.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparisons**: Provides a generalized schema for how valve actions modify tank levels based on pairwise comparisons. For example, V1 (A-B) HIGH results in B increasing by 1.
- **state-prediction-tk11-h08**: Confirms that when V1 is opened and A > B (HIGH), B increases by 1. Example: A=9, B=8 → B becomes 9.
- **state-prediction-tk11-h05**: Defines V1 behavior for EQUAL and LOW states but not HIGH. For EQUAL, A decreases by 1 and B increases by 1; for LOW, A increases by 1, B decreases by 1, and D increases by 1.

## Execution Checklist
1. **Identify Valve and Tanks**: Confirm the valve (V1) and its assigned tanks (A and B).
2. **Determine Comparison State**: Check if A > B (HIGH), A = B (EQUAL), or A < B (LOW). For this case, A=7 and B=4 → HIGH.
3. **Apply Adjustment Rules**: 
   - For V1 HIGH, based on "state-prediction-tk11-h08", B increases by 1. Other tanks (A, C, D) remain unchanged.
4. **Clamp Levels**: Ensure no tank level is negative. In this case, all levels remain non-negative.
5. **Output Result**: Final levels [A, B, C, D] = [7, 5, 9, 8].

## Cautions
- Adjustment patterns for unobserved valve-comparison combinations (e.g., V1 HIGH) may not be fully validated. Use the closest available evidence (e.g., "state-prediction-tk11-h08").
- Always verify that changes align with the valve's assigned tanks and comparison state.
- If no rule exists for a specific scenario, explicitly note the uncertainty and avoid assumptions.

Current observations and environment feedback always override this skill.