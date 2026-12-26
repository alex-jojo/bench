# Valve Action State Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
Use valve-specific rules for tank level changes based on pre-action comparison states (HIGH/EQUAL/LOW). For V3 with LOW comparison state (C < D), decrease B by 1 while leaving other tanks unchanged.

## Retrieved Lessons
- **state-prediction-tk07-h01**: When V3 is opened and comparison is LOW (C < D), decrease B by 1 (e.g., [8,8,8,10] → [8,7,8,10]).
- **state-prediction-tk07-h20**: Confirms V3 LOW (C < D) results in B decreasing by 1 (e.g., [8,4,4,7] → [8,3,4,7]).
- **valve-comparison-state-evaluator**: Ensures correct identification of comparison state between C and D for V3.

## Execution Checklist
1. **Evaluate Comparison State**  
   - For V3, compare C (8) and D (9). Since 8 < 9, the comparison state is LOW.

2. **Apply Valve-Specific Rules**  
   - For V3 with LOW (C < D): Decrease B by 1.  
     - B: 5 → 4  
     - A, C, D remain unchanged.

3. **Clamp Negative Values**  
   - No tank levels drop below zero; no clamping needed.

4. **Return Updated Levels**  
   - Final levels: [6, 4, 8, 9].

## Cautions
- Only applies rules for observed comparison states (LOW for V3). Unobserved cases (e.g., V3 HIGH/EQUAL) are not covered.
- Assumes no external interference during valve operation.
- Requires simultaneous application of all changes to avoid intermediate state inconsistencies.

Current observations and environment feedback always override this skill.