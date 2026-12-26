# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve (V1/V2/V3) based on the comparison between its assigned tanks (HIGH, EQUAL, or LOW).

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison result (HIGH, EQUAL, or LOW) between the valve's two connected tanks.
3. Apply the valve's predefined rules for the comparison type to calculate changes for the two tanks.
4. Update the tanks' levels simultaneously, clamping values to ≥0.
5. Validate that changes align with observed patterns and note unverified cases.

## Retrieved Lessons
- **Valve-comparison-level-prediction**: Use comparison result to infer valve effect.
- **State-prediction-tk03-h08**: V2 (B/C) with LOW (B < C) → B increases by +1, C remains unchanged.
- **State-prediction-tk03-h01**: V2 (B/C) with LOW (B < C) → B increases by +1, C decreases by -1 (conflict with h08).

## Execution Checklist
1. **Compare Tanks**: Confirm the comparison result (HIGH/EQUAL/LOW) between the valve's two connected tanks.
2. **Apply Valve Rules**: 
   - For **V2 (B/C)** with **LOW** (B < C): 
     - B increases by +1.
     - C remains unchanged.
3. **Update Levels**: 
   - A: No change.
   - B: 3 → 4.
   - C: 9 → 9.
   - D: No change.
4. **Validate**: Ensure all levels are non-negative and consistent with the valve's rules.
5. **Note Unverified Cases**: If conflicting rules exist (e.g., V2 LOW), flag for further validation.

## Cautions
- **Rule Conflicts**: V2's LOW case may have conflicting interpretations (B+1/C-1 vs B+1/C-0). Use the most supported rule (from h08) unless evidence contradicts it.
- **Tank Clamping**: Ensure no tank level drops below zero after adjustments.
- **Environment Feedback**: Always override skill logic with current observations or trajectory data.