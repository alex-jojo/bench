# Valve Effect Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 based on the comparison between tanks C and D.

## Possible Strategies
1. **Evaluate the comparison** between tanks C and D. 
2. **Apply the valve effect** based on the comparison result (HIGH, EQUAL, or LOW).
3. **Calculate new tank levels** by applying the fixed delta changes and clamping negative values to zero.

## Retrieved Lessons
- **Valve Effects Based on Tank Comparisons**: V3's effect depends on the comparison between C and D. For HIGH (C > D), B increases by 1, C decreases by 1, and D remains unchanged.
- **State Prediction H02**: Confirms that for V3, HIGH (C > D) triggers B+1, C-1, D-0.
- **State Prediction H20**: Validates that HIGH (C > D) for V3 results in B+1, C-1, D-0.

## Execution Checklist
- **Compare C and D**: Check if C > D (HIGH), C = D (EQUAL), or C < D (LOW).
- **Apply Delta Changes**: 
  - **HIGH (C > D)**: B increases by 1, C decreases by 1, D remains unchanged.
  - **EQUAL (C = D)**: No change to any tank.
  - **LOW (C < D)**: B decreases by 1, C increases by 1, D remains unchanged.
- **Clamp Values**: Ensure all tank levels are non-negative (set to 0 if negative).

## Cautions
- **Inconsistent Rules**: Some retrieved skills show conflicting rules for V3 in HIGH cases. The skill assumes the most consistent rule from state-prediction-tk12-h20.
- **Unverified Cases**: EQUAL comparisons for V3 are not tested in provided trajectories.
- **Clamping**: Always clamp values to zero after applying changes, even if not explicitly mentioned in some skills.

Current observations and environment feedback always override this skill.