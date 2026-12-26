# Predict Valve V3 Equal Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 when the comparison between tanks C and D is EQUAL.

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: Valve V3 affects tanks C and D.
2. **Compare Assigned Tanks**: Check if C and D are equal (EQUAL).
3. **Apply Predefined Effect**: Based on the comparison, apply the effect for V3.
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: Use the comparison between assigned tanks to determine the valve's effect (valve-effects-comparison-based).
- **EQUAL Handling for V3**: When C and D are equal, D increases by 1 (state-prediction-tk05-h09).

## Execution Checklist
- **Check Comparison**: Confirm that tanks C and D are equal (EQUAL).
- **Apply V3 Effect**: If comparison is EQUAL, increase D by 1.
- **Update Tank Levels**: Adjust C and D accordingly, ensuring no negative values.

## Cautions
- **Comparison Evaluation**: Always verify the comparison before applying effects.
- **Clamping Values**: Ensure all tank levels are non-negative after changes.
- **Unverified Cases**: If the comparison is EQUAL but no effect is observed, further data may be needed.

Current observations and environment feedback always override this skill.