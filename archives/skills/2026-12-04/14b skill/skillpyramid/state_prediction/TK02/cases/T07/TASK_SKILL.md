# Valve State Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening a specified valve based on tank comparison states (LOW, EQUAL, HIGH) and predefined adjustment rules.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the comparison state
3. Apply the predefined level adjustments based on the valve and comparison state
4. Clamp all tank levels to non-negative integers

## Retrieved Lessons
- **valve-adjustment-based-on-tank-comparison**: General principle of modifying water levels based on comparison states (LOW, EQUAL, HIGH) between connected tanks.
- **state-prediction-tk02-h16**: Observed that when V3 is opened and C is LOW (C < D), A and C decrease by 1 (e.g., [2,8,7,11] → [1,8,6,11]).
- **state-prediction-tk02-h04**: Confirmed that when V3 is opened and C is LOW (C < D), C decreases by 1 (e.g., [2,8,6,11] → [1,8,5,11]).

## Execution Checklist
1. **Identify Valve and Tanks**: Confirm the valve (V3) and its assigned tanks (C and D).
2. **Compare Levels**: Check the comparison state (LOW) between C (7) and D (9).
3. **Apply Adjustment Rules**:
   - Based on **state-prediction-tk02-h16** and **state-prediction-tk02-h04**, when C is LOW (C < D), V3 decreases C by 1. However, **state-prediction-tk02-h16** also shows A decreases by 1 in some cases, which may be an anomaly.
   - Given conflicting rules, prioritize the majority of skills (h04 and h08) which indicate only C decreases by 1.
4. **Clamp Levels**: Ensure no tank level falls below zero. All levels remain non-negative after adjustment.

## Cautions
- Adjustment rules may vary between skills, leading to potential conflicts (e.g., whether A is affected when opening V3).
- Some rules (e.g., V3 affecting A) may be data anomalies or require further validation.
- Always verify against the current observation and environment feedback to avoid applying outdated or inconsistent rules.

Current observations and environment feedback always override this skill.