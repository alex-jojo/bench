# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve, based on pairwise comparisons and fixed adjustment rules.

## Possible Strategies
1. Identify the valve and its connected tanks (V1 connects A and B)
2. Compare the levels of the connected tanks to determine the comparison result (EQUAL in this case)
3. Apply the valve's fixed adjustment rules for the comparison case
4. Calculate simultaneous level changes for all tanks
5. Enforce minimum zero constraint for all tanks

## Retrieved Lessons
- **tank-comparison-adjustment**: Core logic for applying level changes based on comparisons
- **state-prediction-tk05-h18**: Specific rules for valve effects based on comparisons
- **state-prediction-tk05-h06**: Additional patterns for valve behavior with comparison cases

## Execution Checklist
1. **Valve Identification**: Confirm valve V1 connects tanks A and B
2. **Comparison Check**: Verify A (1) and B (1) are equal (EQUAL)
3. **Apply Rules**: For V1's EQUAL case, no change occurs (per state-prediction-tk05-h18)
4. **Simultaneous Changes**: No adjustments needed for any tanks
5. **Zero Enforcement**: All levels remain non-negative

## Cautions
- Assumes fixed adjustment rules for all comparison cases
- No changes occur for EQUAL comparisons with V1
- Other valves remain inactive during this operation

Current observations and environment feedback always override this skill.