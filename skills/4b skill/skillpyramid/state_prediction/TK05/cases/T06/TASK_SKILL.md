# Valve Effects Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1, V2, or V3) based on the comparison between its assigned tanks (HIGH, EQUAL, or LOW).

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: Determine which valve is being opened (V1: A/B, V2: B/C, V3: C/D) and its assigned tanks.
2. **Compare Assigned Tanks**: Evaluate the comparison (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. **Apply Predefined Effect**: Use the comparison result to trigger the valve's predefined effect (e.g., A-1, B+1 for V1 when HIGH).
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: Valve effects are strictly tied to the comparison between its connected tanks, with changes applied simultaneously (valve-effects-comparison-based).
- **V1 (A/B) HIGH Effect**: When A > B (HIGH), A decreases by 1 and B increases by 1 (state-prediction-tk05-h18).
- **Clamping Rules**: If any tank level becomes negative after changes, set it to zero (valve-effects-comparison-based).

## Execution Checklist
1. **Identify Valve**: Confirm the valve to open (V1 in this case).
2. **Determine Assigned Tanks**: For V1, the assigned tanks are A and B.
3. **Compare Tanks**: Check if A > B (HIGH). In the given case, A=5, B=2 → HIGH.
4. **Apply Effect**: 
   - A decreases by 1 → 5 - 1 = 4.
   - B increases by 1 → 2 + 1 = 3.
5. **Update All Tanks**: 
   - A: 4, B: 3, C: 3 (unchanged), D: 6 (unchanged).
6. **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Ensure the comparison is between the correct tank pairs (A-B for V1).
- Verify that valve effects are applied only to relevant tanks.
- Clamp negative values to zero after all changes.
- If the comparison result is EQUAL or LOW, use the corresponding rules from retrieved skills (state-prediction-tk05-h07).
- The provided trajectory may contain inconsistencies (e.g., step 6 in state-prediction-tk05-h18), so validate results against known rules.