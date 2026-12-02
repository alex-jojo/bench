# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve based on pre-opening comparisons and fixed valve effects.

## Possible Strategies
1. Identify the valve's affected tanks (A/B for V1, B/C for V2, C/D for V3).
2. Evaluate the pre-opening comparison between the valve's assigned tanks.
3. Apply the valve's fixed effect based on the comparison (HIGH, EQUAL, LOW).
4. Clamp all tank levels to zero or higher after applying changes.

## Retrieved Lessons
- **Valve-driven-tank-level-prediction**: Valve effects are strictly determined by the comparison of assigned tanks. For V1 (A/B), EQUAL comparison results in no change.
- **State-prediction-tk06-h14**: V1's EQUAL comparison results in no change to A and B.
- **State-prediction-tk06-h19**: V1's EQUAL comparison results in B decreasing by 1 (conflicting with other rules).

## Execution Checklist
- **Check comparison type**: For V1, compare A and B. The comparison is EQUAL.
- **Apply valve effect**: Since the comparison is EQUAL, no changes to A or B.
- **Update other tanks**: V1 only affects A and B; C and D remain unchanged.
- **Clamp values**: All tanks are non-negative, so no clamping is needed.

## Cautions
- Assumes fixed valve effects per comparison type. If environment feedback contradicts expected outcomes, adjust rules.
- Conflicting rules in retrieved skills (e.g., V1 EQUAL leading to no change vs. B decreasing) may require further data to resolve.
- Always verify results against observed trajectories or problem constraints.

Current observations and environment feedback always override this skill.