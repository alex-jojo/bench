# Valve Effects Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specific valve (V1, V2, or V3) based on the comparison between its assigned tanks (HIGH, EQUAL, or LOW).

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: Determine the valve (V1: A/B, V2: B/C, V3: C/D) and its assigned tanks.
2. **Compare Assigned Tanks**: Evaluate the comparison (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. **Apply Valve Effect**: Use the comparison result to trigger the valve's predefined effect (e.g., A-1, B+1 for V1 when HIGH).
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **V1 (A/B)**: When **A > B (HIGH)**, **A decreases by 1** and **B increases by 1** (confirmed in trajectory H18 and H07).
- **V2 (B/C)**: When **B > C (HIGH)**, **C increases by 1** (observed in H18).
- **V3 (C/D)**: When **C > D (HIGH)**, **D decreases by 1** (observed in H18).
- **Clamping**: All tank levels are clamped to zero if negative.

## Execution Checklist
1. **Identify Valve**: Confirm the valve to open (V1 in this case).
2. **Compare Assigned Tanks**: Check if A > B (HIGH) for V1.
3. **Apply Effect**: 
   - For V1 with HIGH: Subtract 1 from A, add 1 to B.
   - Other tanks (C and D) remain unchanged.
4. **Validate Clamping**: Ensure no tank levels drop below zero.

## Cautions
- Assumes the comparison result (HIGH) is valid and directly triggers the valve's effect.
- Does not handle cases where the comparison is EQUAL or LOW, as their effects are unverified.
- Environment feedback may override this skill if inconsistent with observed patterns.

Current observations and environment feedback always override this skill.