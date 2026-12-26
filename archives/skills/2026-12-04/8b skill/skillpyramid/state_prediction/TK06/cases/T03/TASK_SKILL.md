# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve (V1, V2, or V3) based on initial tank comparisons and fixed adjustment rules.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A & B)
2. Apply the EQUAL comparison rule for V1's fixed adjustment pattern
3. Calculate new levels with simultaneous changes
4. Enforce minimum zero constraint for all tanks

## Retrieved Lessons
- **Valve V1 (A & B) EQUAL Rule:** When A equals B, B decreases by 1 (confirmed by state-prediction-tk06-h11 and state-prediction-tk06-h02).
- **No Indirect Effects:** Only directly connected tanks (A and B) are adjusted when V1 opens.
- **Clamping Rule:** Ensure no tank level drops below zero after adjustments.

## Execution Checklist
1. **Verify Comparison:** Confirm A and B are equal (6 == 6).
2. **Apply V1 Rule:** 
   - A remains unchanged (6)
   - B decreases by 1 (6 → 5)
3. **Maintain Other Tanks:** C and D remain unchanged (6 and 1).
4. **Final Clamp:** All levels are already ≥0.

## Cautions
- Assumes the EQUAL rule for V1 (B decreases by 1) is correct despite conflicting rules in some skills.
- No indirect effects on other tanks (C and D) when V1 opens.
- Always verify the comparison result matches the initial levels.

Current observations and environment feedback always override this skill.