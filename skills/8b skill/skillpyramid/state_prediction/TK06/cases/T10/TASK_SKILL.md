# Valve Operation and Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve (V1, V2, or V3) based on pre-operation tank comparisons and fixed adjustment rules.

## Possible Strategies
1. **Verify Comparison State:** Confirm the relationship between connected tanks (A-B for V1) before opening the valve.
2. **Apply Valve Rules:** Use valve-specific rules for the comparison type (EQUAL in this case) to calculate changes.
3. **Simultaneous Adjustments:** Apply all calculated changes to the tanks at once.
4. **Clamp Levels:** Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V1 (A & B):** When A equals B, B decreases by 1 (per state-prediction-tk06-h11 and state-prediction-tk06-h02). This is consistent with observed examples where equal comparisons trigger B's reduction.
- **No Indirect Effects:** Only tanks directly connected to the valve (A and B for V1) are affected. Other tanks (C and D) remain unchanged unless specified by other rules (not applicable here).
- **Zero-Bound Enforcement:** If any tank's level would drop below zero, it is set to zero. Not applicable in this case.

## Execution Checklist
- **Input Validation:** Ensure the initial levels are [9, 9, 5, 3] and the comparison is EQUAL.
- **Comparison Check:** Confirm A (9) equals B (9) before opening V1.
- **Apply Rule:** Decrease B by 1 (from 9 to 8). A remains unchanged.
- **Final Levels:** [9, 8, 5, 3]. No clamping needed as all values are non-negative.

## Cautions
- **Rule Specificity:** Only apply rules explicitly defined for the valve and comparison type. Avoid extrapolating from unrelated scenarios.
- **No Indirect Changes:** Do not assume changes to non-connected tanks (e.g., C or D) unless explicitly stated in the valve's rules.
- **Data Consistency:** Prioritize rules validated by multiple sources (e.g., state-prediction-tk06-h11 and state-prediction-tk06-h02) to ensure accuracy.

Current observations and environment feedback always override this skill.