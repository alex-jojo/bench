# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3), based on the initial levels and the comparison state (HIGH, EQUAL, LOW) between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the comparison state (LOW in this case)
3. Apply the valve-specific delta rules for the detected comparison state
4. Calculate new levels with zero-clamping for any negative values

## Retrieved Lessons
- **valve-action-abstraction-tk01**: Valve-specific changes depend on the comparison state between assigned tanks. Changes can affect local (assigned) tanks or non-local tanks.
- **state-prediction-tk01-h06**: For V1 with LOW comparison (A < B), A decreases by 1 and B increases by 1. This rule is supported by observed examples.
- **state-prediction-tk01-h10**: For V1 with LOW comparison, A decreases by 1, B increases by 1, and C decreases by 1. This pattern is observed in step 3 of trajectory H10.
- **state-prediction-tk01-h03**: Zero-clamping applies to all tanks after changes, ensuring no level falls below zero.

## Execution Checklist
1. **Identify Valve and Tanks**: V1 connects A and B.
2. **Compare Tanks**: A=0, B=1 → A < B (LOW).
3. **Apply Delta Rules**:
   - A = max(0, 0 - 1) = 0
   - B = 1 + 1 = 2
   - C = 5 - 1 = 4 (based on h10's V1 LOW pattern)
   - D = 8 (no change)
4. **Verify Zero-Clamping**: All levels are non-negative.

## Cautions
- Delta rules are valve-specific and must match exact comparison states.
- Zero-clamping applies to all tanks after changes.
- Unobserved comparison states (e.g., HIGH for V1) may require additional validation.
- Conflicting rules between retrieved skills (e.g., h06 vs h10) should be resolved by prioritizing patterns supported by multiple trajectories.

Current observations and environment feedback always override this skill.