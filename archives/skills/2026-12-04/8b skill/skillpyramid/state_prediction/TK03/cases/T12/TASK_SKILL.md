# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on pre-defined comparison rules (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. Identify the tanks connected to the specified valve (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the connected tanks using the provided comparison metric (HIGH, EQUAL, LOW).
3. Apply valve-specific adjustment rules for the comparison case.
4. Clamp any negative levels to zero.

## Retrieved Lessons
- **Valve Comparison Adjustment**: For V3 (C-D), HIGH (C > D) results in C decreasing by 1 and D increasing by 1.
- **Unresolved Case Handling**: For unresolved scenarios like V3 HIGH, apply deterministic rules from shared logic (C decreases by 1, D increases by 1).
- **Deterministic Changes**: All adjustments occur simultaneously, and negative levels are clamped to zero.

## Execution Checklist
- **Input Validation**: Confirm the specified valve (V3) and comparison (HIGH) are valid.
- **Tank Comparison**: Verify C (7) > D (3) for V3.
- **Apply Adjustments**: 
  - C = 7 - 1 = 6
  - D = 3 + 1 = 4
- **Clamp Values**: Ensure all levels are non-negative (no clamping needed here).
- **Output Result**: Final levels [A, B, C, D] = [8, 7, 6, 4].

## Cautions
- Assumes fixed adjustment rules for each valve-comparison combination.
- Requires exact comparison type (HIGH/EQUAL/LOW) for correct application.
- No evidence rules out alternative patterns for unresolved cases, but the trajectory does not test them.

Current observations and environment feedback always override this skill.