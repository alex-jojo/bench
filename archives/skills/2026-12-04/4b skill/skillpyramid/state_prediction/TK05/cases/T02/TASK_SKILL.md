# Valve Effect Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1, V2, or V3) based on the comparison between its assigned tanks (HIGH, EQUAL, or LOW).

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: Determine which valve is being opened and which tanks it affects (V1: A/B, V2: B/C, V3: C/D).
2. **Compare Assigned Tanks**: Evaluate the comparison (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. **Apply Predefined Effect**: Use the comparison result to trigger the valve's predefined effect (e.g., C increases by 1 for V2 when B = C).
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **V2 (B/C)**: When B = C (EQUAL), C increases by 1 (confirmed in trajectory H11).
- **Valve Effects**: Changes are applied simultaneously to the valve's assigned tanks, with no interaction between valves.
- **Clamping**: Negative values are set to zero after all changes.

## Execution Checklist
1. **Identify Valve**: Confirm the valve to open (V2 in this case).
2. **Determine Assigned Tanks**: V2 affects tanks B and C.
3. **Compare Tanks**: Check if B and C are equal (EQUAL in this case).
4. **Apply Effect**: For V2 with EQUAL comparison, increase C by 1.
5. **Update Levels**: 
   - A: 3 (unchanged)
   - B: 4 (unchanged)
   - C: 4 + 1 = 5
   - D: 8 (unchanged)
6. **Validate**: Ensure all values are non-negative (they are).

## Cautions
- **Comparison Accuracy**: Ensure the comparison is evaluated correctly between the valve's assigned tanks.
- **Rule Limitations**: Rules are based on observed trajectories and may not generalize beyond the provided data.
- **Clamping**: Always check for negative values after applying changes, even if the comparison suggests no change.