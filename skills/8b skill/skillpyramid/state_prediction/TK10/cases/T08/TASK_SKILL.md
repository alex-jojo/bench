# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in four tanks after opening a specified valve, applying delta vectors based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V1/V2/V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Retrieve the delta vector for the valve-comparison pair from predefined rules.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Valve V2 (B & C) LOW (B < C):** Delta vector `[0, 0, 0, +1]` (only D increases by 1).  
  *Example:* Opening V2 on `[4,6,8,11]` (B=6 < C=8) results in `[4,6,8,12]`.

## Execution Checklist
1. **Identify Valve:** Confirm action is `V2`.  
2. **Compare Tanks:** Check B=6 and C=7. Since 6 < 7, comparison is LOW.  
3. **Apply Delta Vector:** Use `[0, 0, 0, +1]` for V2 LOW.  
4. **Update Levels:**  
   - A: `8 + 0 = 8`  
   - B: `6 + 0 = 6`  
   - C: `7 + 0 = 7`  
   - D: `10 + 1 = 11`  
5. **Clamp Values:** All values are non-negative, no clamping needed.

## Cautions
- Ensure the delta vector matches the valve and comparison case.  
- Verify all four tanks are updated simultaneously.  
- Clamp results to zero if any value becomes negative.  
- This skill assumes the delta vector `[0, 0, 0, +1]` for V2 LOW, based on observed examples.  
- No partial updates; all deltas are applied at once.  

Current observations and environment feedback always override this skill.