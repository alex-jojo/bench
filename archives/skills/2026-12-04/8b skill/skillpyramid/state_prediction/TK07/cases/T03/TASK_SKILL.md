# Valve Adjustment Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening a valve (V1-V3) by applying standardized comparison-based adjustments from the shared valve adjustment logic.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A & B, V2: B & C, V3: C & D).
2. **Compare Tank Levels**: Evaluate the comparison state (HIGH, EQUAL, LOW) between the connected tanks.
3. **Apply Adjustment Rules**: Use the shared valve adjustment logic to calculate level changes based on the comparison and valve.
4. **Clamp Negative Values**: Ensure all tank levels are non-negative by setting any negative values to zero.
5. **Return Updated Levels**: Output the adjusted [A, B, C, D] after applying the valve's comparison-based changes.

## Retrieved Lessons
- **Valve Adjustment Logic**: When opening a valve, the comparison between its connected tanks determines the adjustment rules. For V1 (A & B), a HIGH comparison (A > B) results in B decreasing by 1 and C increasing by 1. All changes are applied simultaneously, and negative values are clamped to zero.

## Execution Checklist
- **Step 1: Validate Valve and Comparison**: Confirm the valve (V1) and comparison (HIGH) are correct. For V1, check A (7) > B (5) to confirm HIGH.
- **Step 2: Apply Adjustments**: 
  - B (5) decreases by 1 → 4.
  - C (10) increases by 1 → 11.
  - A and D remain unchanged (7 and 3).
- **Step 3: Clamp Values**: All values are non-negative, so no clamping is needed.
- **Step 4: Output Result**: Final levels [7, 4, 11, 3].

## Cautions
- **Assumption of Consistent Rules**: The adjustment rules are based on observed patterns and may not account for all edge cases.
- **Comparison Accuracy**: Ensure the comparison (HIGH/EQUAL/LOW) is correctly determined before applying adjustments.
- **Simultaneous Changes**: All adjustments are applied at once, so intermediate steps are not allowed.

Current observations and environment feedback always override this skill.