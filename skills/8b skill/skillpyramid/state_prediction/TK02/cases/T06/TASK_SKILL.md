# Valve-Driven Tank Adjustment via Comparative Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

## Possible Strategies
1. **Identify valve connections**: Determine which tanks are connected to the opened valve (V2 connects B and C).
2. **Compare connected tanks**: Evaluate the comparison metric (HIGH, EQUAL, LOW) between the connected tanks (B and C).
3. **Apply adjustment rules**: Use the comparison result to determine the adjustment pattern for the valve.
4. **Simultaneously update all tanks**: Apply the adjustments to all tanks while ensuring non-negative levels.

## Retrieved Lessons
- **Valve V2 (B and C)**: 
  - For **HIGH** (B > C), the **left tank (B)** decreases by 1, and the **right tank (C)** remains unchanged.
  - For **LOW** (B < C), the **left tank (B)** increases by 1, and the **right tank (C)** remains unchanged.
  - For **EQUAL** (B = C), no change occurs.
- **Non-negative constraints**: Clamp tank levels to zero if any level drops below zero after adjustments.

## Execution Checklist
- **Step 1**: Confirm the valve is V2, connecting tanks B and C.
- **Step 2**: Compare B (7) and C (4). Since B > C, the comparison is **HIGH**.
- **Step 3**: Apply the HIGH rule for V2: decrease B by 1 (7 → 6), leave C unchanged (4).
- **Step 4**: Ensure all tanks remain non-negative. A (1), B (6), C (4), D (8) are all ≥ 0.
- **Step 5**: Output the final levels: [1, 6, 4, 8].

## Cautions
- **Comparison accuracy**: Ensure the comparison metric (HIGH, LOW, EQUAL) is correctly applied to the connected tanks.
- **Non-negative constraints**: Always clamp levels to zero if adjustments result in negative values.
- **Valve specificity**: Only the specified valve (V2) affects its connected tanks; other valves remain inactive.

Current observations and environment feedback always override this skill.