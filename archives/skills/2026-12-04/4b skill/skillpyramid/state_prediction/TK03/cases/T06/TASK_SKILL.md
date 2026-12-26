# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparisons between its assigned tanks, applying fixed change patterns for each comparison case.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison result (HIGH, EQUAL, LOW) between the valve's two tanks.
3. Apply the valve's predefined rules for the comparison type.
4. Update all affected tanks simultaneously, clamping values to ≥0.

## Retrieved Lessons
- **Valve-comparison-level-prediction**: Use comparison-based rules to calculate level changes.
- **State-prediction-tk03-h08**: V2 (B/C) with LOW (B < C) → B increases by +1, C remains unchanged.
- **State-prediction-tk03-h01**: V2 (B/C) with LOW (B < C) → B increases by +1, C decreases by 1 (conflict with h08).

## Execution Checklist
1. **Identify Valve and Tanks**: Confirm valve is V2 (B/C).
2. **Determine Comparison**: Check if B < C (LOW). Current levels: B=4, C=8 → LOW.
3. **Apply Rule for V2 LOW**: B increases by +1, C remains unchanged.
4. **Update Levels**: 
   - A: 2 (unchanged)
   - B: 4 + 1 = 5
   - C: 8 (unchanged)
   - D: 3 (unchanged)
5. **Clamp Values**: All values ≥0 → no changes needed.

## Cautions
- Conflicting rules between retrieved skills (e.g., h01 vs h08) may require further validation.
- Only the specified valve affects its assigned tanks; other valves are inactive.
- Always verify that changes align with observed patterns and unverified cases are noted.
- Tank levels cannot drop below zero.