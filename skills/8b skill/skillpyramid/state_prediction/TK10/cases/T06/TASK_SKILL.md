# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on predefined delta vectors, applying changes simultaneously to all tanks with clamping to zero.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is being opened (V1, V2, or V3).
2. **Determine Comparison Case**: Compare the tanks connected to the valve to determine if the comparison is HIGH, EQUAL, or LOW.
3. **Retrieve Delta Vector**: Use the valve-comparison case to get the predefined delta vector.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector, clamping any negative values to zero.

## Retrieved Lessons
- **Valve V3 (C and D)**: When the comparison is HIGH (C > D), the delta vector is `[0, 0, +1, -1]`.
- **Delta Vector Application**: All four tanks are updated simultaneously using the formula `next_state[i] = max(0, before[i] + delta[i])`.

## Execution Checklist
- **Step 1: Identify Valve**  
  - Valve is specified as V3.
- **Step 2: Determine Comparison Case**  
  - Compare C (7) and D (5). Since 7 > 5, the comparison case is HIGH.
- **Step 3: Retrieve Delta Vector**  
  - For V3 and HIGH comparison, the delta vector is `[0, 0, +1, -1]`.
- **Step 4: Apply Delta Vector**  
  - Apply the delta vector to all four tanks:  
    - A: 7 + 0 = 7  
    - B: 3 + 0 = 3  
    - C: 7 + 1 = 8  
    - D: 5 - 1 = 4  
  - Clamp all values to ensure they are non-negative (no changes needed here).

## Cautions
- Ensure the delta vector is specific to the valve and comparison case.
- Verify all four tanks are updated simultaneously.
- Clamp negative values to zero if necessary.

Current observations and environment feedback always override this skill.