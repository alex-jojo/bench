# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens by applying comparison-based adjustments for V1/V2/V3, ensuring non-negative levels.

## Possible Strategies
1. Identify the valve and its connected tanks (V3 connects C and D).
2. Compare the connected tanks (C=7, D=7 → EQUAL).
3. Apply the EQUAL adjustment rule: increase the right tank (D) by 1.
4. Clamp values to ensure no tank drops below zero.

## Retrieved Lessons
- **Valve-comparison-adjustment**: For EQUAL comparisons, the right tank increases by 1.
- **State-prediction-tk01-h16**: Only the specified valve (V3) is active; other valves remain inactive.
- **State-prediction-tk01-h13**: Adjustments apply simultaneously to connected tanks (C and D).

## Execution Checklist
- **Input**: Current levels [5, 3, 7, 7], valve V3, comparison EQUAL.
- **Step 1**: Confirm V3 connects C (7) and D (7).
- **Step 2**: Since comparison is EQUAL, apply rule: D += 1 → D = 8.
- **Step 3**: Clamp values (all ≥ 0).
- **Output**: Final levels [5, 3, 7, 8].

## Cautions
- Assumes predefined rules for EQUAL comparisons; no explicit examples for HIGH in V3.
- Only V3 is active; other valves (V1, V2) have no effect.
- Ensure adjustments apply simultaneously to C and D.

Current observations and environment feedback always override this skill.