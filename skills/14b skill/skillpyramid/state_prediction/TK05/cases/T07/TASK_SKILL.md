# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specified valve, based on comparison cases (HIGH, EQUAL, LOW) between assigned tanks.

## Possible Strategies
1. Identify the valve (V1: A-B, V2: B-C, V3: C-D).
2. Compare assigned tanks to determine the case (HIGH, EQUAL, LOW).
3. Apply the corresponding delta vector from observed rules.
4. Clamp negative values to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-comparisons**: General framework for conditional delta vectors based on pairwise comparisons.
- **state-prediction-tk05-h20**: Confirmed V1 EQUAL case delta [-1, 0, 0, 0] and V2 LOW case delta [1, 0, 1, 0].
- **state-prediction-tk05-h09**: Observed V1 HIGH case delta [-1, +1, 0, +1] (e.g., step 3: [10,8,8,10] → [8,9,9,11]).

## Execution Checklist
1. **Identify Valve**: V1 is assigned to tanks A and B.
2. **Determine Comparison Case**: 
   - Current levels: A=2, B=1 → A > B → **HIGH**.
3. **Apply Delta Vector**: 
   - From **state-prediction-tk05-h09**, V1 HIGH case delta is `[-1, +1, 0, +1]`.
4. **Update Levels**:
   - A: 2 - 1 = 1
   - B: 1 + 1 = 2
   - C: 7 + 0 = 7
   - D: 8 + 1 = 9
5. **Clamp Negatives**: All values are non-negative.

## Cautions
- Rules for unobserved cases (e.g., V1 in EQUAL or LOW) are not defined here.
- Delta vectors may vary across trajectories; use only confirmed rules.
- Always verify against the current environment's rule table if available.

Current observations and environment feedback always override this skill.