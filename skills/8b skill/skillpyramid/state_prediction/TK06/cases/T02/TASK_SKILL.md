# Valve Effect Prediction for Tank Level Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve (V1, V2, or V3) based on the relative levels of its connected tanks before the operation.

## Possible Strategies
1. Identify the tanks connected to the target valve (V2 connects B and C)
2. Compare the specified tanks (B vs C) using the given comparison result (LOW)
3. Apply fixed adjustment rules for V2 when comparison is LOW
4. Calculate new levels with overflow protection (no negative values)

## Retrieved Lessons
- **Valve V2 (B & C) LOW (B < C):** 
  - **A increases by 1**
  - **C decreases by 1**
  - **D decreases by 1**
  - *Example:* [4,2,3,9] → [5,2,2,8] (A+1, C-1, D-1)

## Execution Checklist
1. **Verify Comparison:** Confirm B (2) < C (4) matches the LOW condition
2. **Apply Adjustments:**
   - A: 5 + 1 = 6
   - B: 2 (unchanged)
   - C: 4 - 1 = 3
   - D: 0 - 1 = -1 → clamp to 0
3. **Final Levels:** [6, 2, 3, 0]

## Cautions
- Assumes fixed adjustment rules for each valve-comparison pair
- Requires accurate initial comparison assessment
- Clamp values to ≥0 after adjustments

Current observations and environment feedback always override this skill.