# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specific valve (V1, V2, or V3), based on the initial levels and the comparison state between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Compare the assigned tanks to determine the comparison state (HIGH, EQUAL, LOW)
3. Apply the predefined delta rules for the valve and comparison state combination
4. Update all tank levels simultaneously, clamping negative values to zero

## Retrieved Lessons
- **valve-action-abstraction-tk01** provides the general framework for valve-state prediction, emphasizing atomic changes and zero-flooring.
- **state-prediction-tk01-h06** specifies that for V1 with LOW comparison (A < B), A decreases by 1 and B increases by 1.
- **state-prediction-tk01-h10** confirms that V1's LOW state affects A and B directly, though some trajectories show additional changes to C.
- **state-prediction-tk01-h12** notes that V1's LOW state may also decrease C by 1, but this is not universally observed.

## Execution Checklist
1. **Identify Valve Assignment**:
   - V1: Tanks A and B
2. **Compare Assigned Tanks**:
   - Initial levels: A=3, B=7 → A < B (LOW)
3. **Apply Delta Rules for V1-LOW**:
   - Based on **state-prediction-tk01-h06**, A decreases by 1, B increases by 1.
   - Other tanks (C and D) remain unchanged unless additional rules apply (e.g., **state-prediction-tk01-h10** suggests C decreases by 1).
4. **Calculate New Levels**:
   - A: 3 - 1 = 2
   - B: 7 + 1 = 8
   - C: 6 (unchanged, unless C-1 applies)
   - D: 4 (unchanged)
5. **Zero-Flooring Check**:
   - All levels are non-negative.

## Cautions
- Delta rules for V1-LOW may vary between trajectories (e.g., some show C-1, others do not). Prioritize **state-prediction-tk01-h06** for this case.
- Ensure no tank level falls below zero after adjustments.
- Only the specified valve (V1) is active; other valves remain inactive.

Current observations and environment feedback always override this skill.