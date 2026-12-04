# Valve Action Prediction for TK05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve, using comparison-based rules and fixed deltas for each valve-comparison state.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tank levels to determine the state (HIGH, EQUAL, LOW)
3. Apply the pre-defined delta for the valve and comparison state
4. Clamp any negative values to zero

## Retrieved Lessons
- **valve-action-comparison-based**: Valve-specific changes depend on the comparison state between assigned tanks.
- **state-prediction-tk05-h20**: For V3 EQUAL, D increases by 1 (observed in trajectory H20).
- **state-prediction-tk05-h02**: For V3 EQUAL, D increases by 1 (confirmed in trajectory H02).

## Execution Checklist
1. **Identify Valve and Tanks**: V3 connects tanks C (index 2) and D (index 3).
2. **Compare Tanks**: Given [A=8, B=8, C=9, D=9], C = D → **EQUAL**.
3. **Apply Delta for V3 EQUAL**: 
   - From **state-prediction-tk05-h20** and **state-prediction-tk05-h02**, D increases by 1.
   - No changes to A, B, or C are indicated for this case.
4. **Clamp Values**: All levels remain non-negative.
5. **Final Levels**: [8, 8, 9, 10].

## Cautions
- Only apply deltas explicitly supported by the retrieved skills (e.g., V3 EQUAL → D+1).
- Do not assume changes to non-connected tanks (A, B) unless explicitly stated.
- Zero-clamping is mandatory for any negative result (not needed here).

Current observations and environment feedback always override this skill.