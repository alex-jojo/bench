# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison result (HIGH, EQUAL, LOW) between the valve's assigned tanks.
3. Apply the predefined effect based on the comparison result.
4. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **Valve Effects Based on Tank Comparisons**: For V1 (A-B), when comparison is LOW (A < B), the right tank (B) increases by 1, and the left tank (A) remains unchanged.
- **State Prediction TK10-H13**: V1's effect for HIGH (A > B) is [ +1, 0, -1, +1 ], but for LOW (A < B), the effect is determined by the comparison result.
- **State Prediction TK10-H01**: For V1, when A < B (LOW), the left tank (A) increases by 1.

## Execution Checklist
1. **Identify Valve and Tanks**: V1 is assigned to tanks A and B.
2. **Determine Comparison**: The comparison between A and B is LOW (A < B).
3. **Apply Effect**: 
   - Based on the comparison result (LOW), the right tank (B) increases by 1.
   - A remains unchanged.
4. **Clamp Values**: Ensure all tank levels are non-negative.

## Cautions
- The effect for V1 when comparison is LOW is determined by the comparison result, not by tank values beyond the comparison.
- If discrepancies arise between retrieved skills, prioritize the most general rule (e.g., "valve-effects-based-on-tank-comparisons").
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.