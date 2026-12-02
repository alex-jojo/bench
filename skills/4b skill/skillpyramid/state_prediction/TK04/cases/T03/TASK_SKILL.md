# Valve Effect Prediction for V3 Based on C/D Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening V3, specifically when the comparison between tanks C and D is HIGH.

## Possible Strategies
1. Compare the current levels of tanks C and D to determine the comparison result (HIGH, EQUAL, or LOW).
2. Apply the predefined effect for V3 based on the comparison result.
3. Calculate the new levels for all tanks after applying the valve's effect.
4. Clamp any tank levels below zero to zero.

## Retrieved Lessons
- **valve-effect-determination-based-on-tank-comparison**: Use the comparison between assigned tanks (C/D for V3) to select the valve's effect. For HIGH (C > D), D increases by 1 while C remains unchanged.

## Execution Checklist
- **Compare tanks C and D**: Check if C > D (HIGH). Current values: C=6, D=3 → HIGH.
- **Apply V3 effect**: D increases by 1 (3 → 4), C remains at 6.
- **Calculate final levels**: A=2, B=3, C=6, D=4. No negative values, so no clamping needed.

## Cautions
- Ensure the comparison is strictly between tanks C and D (not other tanks).
- Verify that the effect applies only to the assigned tanks (C/D) for V3.
- If the comparison were EQUAL or LOW, different effects would apply (e.g., EQUAL: D increases by 1; LOW: C increases by 1, D decreases by 1).
- Always validate that no tank levels drop below zero after applying changes.

Current observations and environment feedback always override this skill.