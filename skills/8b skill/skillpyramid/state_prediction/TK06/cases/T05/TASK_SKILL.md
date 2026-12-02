# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the relative levels of its connected tanks before the operation.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A & B, V2: B & C, V3: C & D).
2. **Compare Tank Levels**: Evaluate the comparison result (HIGH, EQUAL, LOW) between the connected tanks before opening the valve.
3. **Apply Valve Rules**: Use the fixed adjustment rules for the specified comparison type and valve.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V3 (C & D) LOW Case**: 
  - **D decreases by 1**, **B increases by 1** (based on observed trajectory H08).
  - **C remains unchanged** (based on rule from H02).
  - **Clamp levels to ≥0** after adjustments.

## Execution Checklist
- **Input Validation**: Confirm the initial levels [A, B, C, D] and the specified valve (V1, V2, or V3).
- **Comparison Check**: Verify the comparison result (HIGH, EQUAL, LOW) between the connected tanks.
- **Adjustment Application**: 
  - For **V3 (C & D) LOW**: 
    - **D** decreases by 1.
    - **B** increases by 1.
    - **C** remains unchanged.
- **Clamping**: Set any negative levels to zero.
- **Output**: Provide the updated levels in [A, B, C, D] order.

## Cautions
- **Rule Consistency**: The rules for V3's LOW case may vary between retrieved skills (e.g., B increases vs. C remains unchanged). Use the most consistent and evidence-backed rule (e.g., trajectory H08).
- **Unobserved Cases**: Avoid applying rules for untested scenarios (e.g., V3's EQUAL or HIGH cases).
- **Simultaneous Changes**: Ensure all adjustments are applied at once, not sequentially.

Current observations and environment feedback always override this skill.