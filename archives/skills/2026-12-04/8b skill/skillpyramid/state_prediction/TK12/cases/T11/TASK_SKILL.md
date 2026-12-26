# Tank Level Prediction After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D)
2. Compare the left tank (C) to the right tank (D) using the provided comparison result (HIGH)
3. Apply the fixed adjustment rule for V3 when comparison is HIGH: decrease the left tank (C) by 1
4. Maintain other tanks (A and B) unchanged
5. Clamp all levels to ≥0 if negative

## Retrieved Lessons
- For valve V3 (C-D connection): 
  - When comparison is HIGH (C > D), decrease C by 1
  - When comparison is EQUAL (C == D), leave C unchanged
  - When comparison is LOW (C < D), increase C by 1
- All adjustments occur simultaneously
- Tank levels cannot drop below zero

## Execution Checklist
- Verify the valve is V3 (connected to C and D)
- Confirm comparison is HIGH (C > D)
- Subtract 1 from tank C
- Leave tank D unchanged
- Ensure all levels remain non-negative

## Cautions
- This skill assumes fixed adjustment rules for V3 with HIGH comparison
- Only applies to the specific C-D connection
- Does not account for cascading effects beyond the connected pair
- Requires correct initial comparison evaluation

Current observations and environment feedback always override this skill.