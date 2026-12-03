# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, using comparison-based adjustment rules for the connected tanks.

## Possible Strategies
1. Identify the tanks connected to the specified valve (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the connected tanks to determine the comparison type (HIGH/EQUAL/LOW)
3. Apply the valve-specific adjustment rules for the comparison type
4. Clamp all tank levels to zero if they would otherwise be negative

## Retrieved Lessons
- **Valve V3 Adjustment Rule**: When C > D (HIGH), decrease C by 1. This is derived from the tank-comparison-adjustment skill's V3 rules.
- **Simultaneous Changes**: All adjustments occur at once, as specified in the benchmark description.
- **Clamping Rule**: Any resulting level below zero is set to zero, per the benchmark constraints.

## Execution Checklist
- **Valve Identification**: Confirm the valve is V3 (connected to C and D)
- **Comparison Check**: Verify C (7) > D (5) = HIGH
- **Apply Adjustment**: Decrease C by 1 (7 → 6)
- **Clamp Values**: All levels [7, 3, 6, 5] are non-negative

## Cautions
- Assumes the comparison type is accurately determined from initial levels
- Only applies the specified valve's adjustment rules
- Does not account for external factors or trajectory anomalies mentioned in other skills

Current observations and environment feedback always override this skill.