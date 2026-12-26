# Valve Adjustment Prediction for TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in tanks A, B, C, D after opening a specified valve based on the comparison state between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison state (HIGH, EQUAL, LOW) between the assigned tanks
3. Apply the valve-specific adjustment rules for that comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- From *valve-adjustment-based-on-tank-comparison*: 
  - Only the specified valve opens once, and adjustments are determined by the comparison state of its assigned tanks.
  - Tank levels cannot be negative; set to zero if adjustments would otherwise cause them to drop below zero.
- From *state-prediction-tk02-h06*:
  - V1 (A-B) increases A by +1 when A is LOW compared to B.
- From *state-prediction-tk02-h08*:
  - V1 (A-B) increases A by +1 when A is LOW compared to B.
  - V3 (C-D) increases C by +1 when C is HIGH compared to D.
- From *state-prediction-tk02-h11*:
  - V1 (A-B) increases A by +1 when A and B are EQUAL.
  - V2 (B-C) decreases A by -1, increases B by +1, and increases D by +1 when B is LOW compared to C.

## Execution Checklist
1. **Identify Valve and Tanks**:
   - V1 connects tanks A and B.
   - V2 connects tanks B and C.
   - V3 connects tanks C and D.

2. **Determine Comparison State**:
   - Compare the levels of the assigned tanks.
   - Use HIGH when the left level exceeds the right, EQUAL when they match, and LOW when the left level is smaller.

3. **Apply Adjustment Rules**:
   - For **V1 (A-B)**:
     - If comparison is **LOW** (A < B): Increase A by +1.
     - If comparison is **EQUAL** (A = B): Increase A by +1 and decrease D by -1.
     - If comparison is **HIGH** (A > B): Decrease A by -1 and increase B by +1.
   - For **V2 (B-C)**:
     - If comparison is **LOW** (B < C): Decrease A by -1, increase B by +1, and increase D by +1.
     - If comparison is **EQUAL** (B = C): Increase B by +1 and decrease D by -1.
     - If comparison is **HIGH** (B > C): Decrease B by -1 and increase C by +1.
   - For **V3 (C-D)**:
     - If comparison is **LOW** (C < D): Decrease C by -1 and decrease A by -1.
     - If comparison is **EQUAL** (C = D): Increase C by +1 and decrease A by -1.
     - If comparison is **HIGH** (C > D): Increase C by +1.

4. **Clamp Levels to Zero**:
   - After applying adjustments, ensure no tank level is below zero. If a level would be negative, set it to zero.

## Cautions
- Adjustment rules are valve-specific and depend on the exact comparison state. Rules for untested states (e.g., V1 in HIGH, V2 in HIGH, V3 in LOW) are inferred from patterns in the retrieved skills and may not be universally applicable.
- The problem statement indicates that each valve has fixed changes for each comparison case, but the retrieved skills do not explicitly define all cases. The current solution assumes a symmetric adjustment pattern for V1 in HIGH (decrease A by -1, increase B by +1) based on the observed pattern for LOW comparisons.
- If a resulting level is below zero after adjustments, it must be clamped to zero, as specified in the problem description.

Current observations and environment feedback always override this skill.