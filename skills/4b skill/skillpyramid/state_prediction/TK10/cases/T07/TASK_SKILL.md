# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve (V1, V2, or V3) based on predefined delta rules tied to valve-comparison states.

## Possible Strategies
1. Identify the active valve and its assigned tanks
2. Determine the comparison case (HIGH, EQUAL, or LOW) based on the before-state values of the assigned tanks
3. Retrieve the delta vector for the valve and comparison case from the applicable rule set
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative
5. Return the updated tank levels

## Retrieved Lessons
- **V1 (A/B) HIGH**: Delta [1, 0, -1, +1] (from state-prediction-tk10-h04 and h19)
- **Comparison case analysis**: Must be determined based on the valve's assigned tanks (A/B for V1)
- **Delta application**: All four tanks are updated simultaneously using the retrieved vector
- **Clamping**: Negative values are set to zero

## Execution Checklist
1. **Valve Identification**: Confirm the active valve (V1 in this case)
2. **Comparison Case Analysis**: 
   - For V1, compare A and B values
   - Given [8, 6, 8, 7], A=8 > B=6 → HIGH
3. **Delta Vector Retrieval**: 
   - Use V1 HIGH rule: [1, 0, -1, +1]
4. **Tank Level Calculation**:
   - A: 8 + 1 = 9
   - B: 6 + 0 = 6
   - C: 8 + (-1) = 7
   - D: 7 + 1 = 8
5. **Value Clamping**: All values are non-negative, no changes needed

## Cautions
- Assumes consistent delta rules across valves; may need adjustment if valve behavior is inconsistent
- Contradictions in rule sets (e.g., state-prediction-tk10-h04's final step) may require manual verification
- This skill uses evidence from specific trajectory steps (h04, h19) and may not generalize to all scenarios
- Current observations and environment feedback always override this skill