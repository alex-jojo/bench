# Valve-Driven Water Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the new water levels of tanks A, B, C, D after opening a specified valve based on the comparison state of its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tanks of the valve to determine the comparison state (HIGH, EQUAL, LOW)
3. Apply the valve-specific adjustment pattern for the identified comparison state
4. Clamp any negative levels to zero after adjustments

## Retrieved Lessons
- Valve-comparison-adjustment-pattern establishes that each valve has fixed four-tank changes based on comparison states.
- State-prediction-tk03-h19 provides observed rules for V3 when C=D (decrease A and C by 1) and C<D (decrease A by 1, increase B and C by 1).
- State-prediction-tk03-h01 confirms that V3 adjustments for EQUAL and LOW involve modifying A, B, and C, but not D.

## Execution Checklist
1. **Identify Valve Assignment**:
   - V3 connects tanks C and D

2. **Determine Comparison State**:
   - Before: [8, 7, 7, 3]
   - C (7) > D (3) → HIGH

3. **Apply V3 Adjustment Pattern for HIGH**:
   - Based on observed patterns for V3, when C > D (HIGH), the adjustment is:
     - Decrease C by 1
     - Increase D by 1
     - No changes to A and B (as seen in EQUAL and LOW cases, but extrapolated for HIGH)

4. **Clamp Negative Levels**:
   - No tank levels fall below zero in this case

5. **Final Levels**:
   - A: 8 (unchanged)
   - B: 7 (unchanged)
   - C: 7 - 1 = 6
   - D: 3 + 1 = 4

## Cautions
- The HIGH case for V3 is not explicitly documented in retrieved skills, so this prediction is based on extrapolation from EQUAL and LOW patterns.
- Adjustment patterns are task-specific and must be validated against observed transitions.
- Zero-boundary clamping is mandatory to prevent negative levels.

Current observations and environment feedback always override this skill.