# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels after opening a specified valve (V1, V2, or V3) based on the initial levels and comparison case (HIGH/LOW/EQUAL).

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case between the assigned tanks
3. Retrieve the predefined delta vector for the valve-comparison case combination
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-delta-application**: Core logic for applying delta vectors and clamping negative values
- **state-prediction-tk11-h01**: Defines specific delta vectors for V1 (EQUAL/LOW/HIGH) and V3 (HIGH)
- **state-prediction-tk11-h06**: Confirms V3's HIGH case delta as [0, -1, -1, 0]

## Execution Checklist
1. **Identify Valve Assignment**:
   - V1: Tanks A and B
   - V2: Tanks B and C
   - V3: Tanks C and D

2. **Determine Comparison Case**:
   - Compare the assigned tanks (e.g., for V3: compare C and D)
   - Use LOW when left tank (C) is less than right tank (D)

3. **Retrieve Delta Vector**:
   - For V3's HIGH case, use [0, -1, -1, 0] (from state-prediction-tk11-h01 and h06)
   - **Note**: No explicit delta is provided for V3's LOW case in retrieved skills

4. **Apply Delta Vector**:
   - Add delta values to initial levels [3, 7, 1, 9]
   - For V3's HIGH case: [3+0, 7-1, 1-1, 9+0] = [3, 6, 0, 9]

5. **Clamp Negative Values**:
   - Ensure no tank level is below zero (already satisfied in this case)

## Cautions
- The delta vector for V3's LOW case is **not explicitly defined** in retrieved skills
- Assumes the rule table maps V3-HIGH to [0, -1, -1, 0] based on trajectory evidence
- Requires explicit delta vectors for unobserved cases (e.g., V3-LOW) to produce accurate predictions
- Does not handle unobserved valve-comparison combinations without additional data

Current observations and environment feedback always override this skill.