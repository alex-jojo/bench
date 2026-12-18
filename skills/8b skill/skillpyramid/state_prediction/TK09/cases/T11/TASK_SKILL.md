# Predict Valve Effect on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Determine the comparison case** (HIGH, EQUAL, LOW) between the connected tanks using the before state.
3. **Retrieve the delta vector** for the valve-comparison pair from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously, clamping values to ≥0.

## Retrieved Lessons
- **Valve V1 (A-B)**: For EQUAL comparison, the delta vector is `[0, 0, 0, 0]` (no change to any tank). This is derived from state-prediction-tk09-h09, which explicitly states the delta for V1's EQUAL case.
- **Clamping Rule**: All tank levels must be set to 0 if negative after applying deltas.
- **Simultaneous Updates**: Deltas are applied to all tanks at once, even if the valve only connects two tanks.

## Execution Checklist
- **Step 1**: Confirm the valve is V1 (as per the action).
- **Step 2**: Compare A and B levels (8 and 8) → EQUAL.
- **Step 3**: Use delta vector `[0, 0, 0, 0]` for V1 and EQUAL.
- **Step 4**: Apply delta to all tanks:  
  - A: `8 + 0 = 8`  
  - B: `8 + 0 = 8`  
  - C: `2 + 0 = 2`  
  - D: `5 + 0 = 5`  
- **Step 5**: Clamp all values to ≥0 (no changes needed).

## Cautions
- **Unresolved Cases**: Delta rules for V1's EQUAL case are explicitly defined, but other comparison cases (HIGH, LOW) for V1 are not tested.
- **Clamping**: Ensure all values are ≥0 after applying deltas.
- **Consistency**: Verify the delta vector matches the expected change for the valve-comparison pair.

Current observations and environment feedback always override this skill.