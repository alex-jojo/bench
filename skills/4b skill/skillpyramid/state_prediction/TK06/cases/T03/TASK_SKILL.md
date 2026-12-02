# Valve-Driven Tank Level Prediction (TK06)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve based on pre-opening comparisons between assigned tanks. The valve's effect is determined by the comparison (HIGH, EQUAL, LOW) between its assigned tanks.

## Possible Strategies
1. **Evaluate Pre-Opening Comparison**: Compare the left and right tanks of the active valve (e.g., A & B for V1, B & C for V2, C & D for V3).
2. **Apply Valve Effect**: 
   - **V1 (A & B)**: 
     - HIGH (A > B): A decreases by 1, B remains unchanged.
     - EQUAL (A = B): No change.
     - LOW (A < B): A increases by 1, B remains unchanged.
   - **V2 (B & C)**: 
     - HIGH (B > C): C increases by 1, B remains unchanged.
     - EQUAL (B = C): No change.
     - LOW (B < C): C decreases by 1, B remains unchanged.
   - **V3 (C & D)**: 
     - HIGH (C > D): C decreases by 1, D increases by 1.
     - EQUAL (C = D): No change.
     - LOW (C < D): C increases by 1, D decreases by 1.
3. **Update Tank Levels**: Apply changes simultaneously to all affected tanks, clamping values to zero if negative.

## Retrieved Lessons
- **Valve-Driven Tank Level Prediction**: Rules for V1, V2, and V3 effects based on comparisons between assigned tanks.
- **State-Prediction-TK06-H14**: Confirms V1 EQUAL results in no change, aligns with the main skill's logic.
- **State-Prediction-TK06-H19**: Resolves inconsistencies in V1 EQUAL cases by prioritizing consistent, observed patterns.

## Execution Checklist
- **Check Valve**: Confirm the active valve (V1 in this case).
- **Compare Tanks**: Evaluate the comparison between the valve's assigned tanks (A & B for V1).
- **Apply Effect**: 
  - For EQUAL comparison, no changes to A or B.
  - For HIGH/LOW, adjust tanks as per the valve's rules.
- **Clamp Values**: Ensure all tank levels are non-negative after adjustments.

## Cautions
- **Assumptions**: Relies on accurate comparison evaluation and consistent valve behavior.
- **Inconsistencies**: Some skills (e.g., state-prediction-tk06-h02) suggest different rules for EQUAL comparisons, but the main skill's logic is prioritized.
- **Edge Cases**: If tank levels reach zero, clamping is enforced. Unobserved valve behaviors (e.g., V3 HIGH) may require further data.

Current observations and environment feedback always override this skill.