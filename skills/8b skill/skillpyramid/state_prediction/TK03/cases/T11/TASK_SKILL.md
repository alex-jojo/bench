# Valve Effect Prediction (TK03)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1/V2/V3) based on pre-action comparison states (HIGH/EQUAL/LOW) and deterministic adjustment rules.

## Possible Strategies
1. Verify valve assignment (V3 connects C-D)
2. Confirm comparison state (EQUAL between C and D)
3. Apply deterministic level adjustments for V3's EQUAL case
4. Clamp values to non-negative range

## Retrieved Lessons
- **Valve V3 (C-D) EQUAL case**: 
  - C decreases by 1, D increases by 1 (from valve-comparison-adjustment and state-prediction-tk03-h05)
  - Confirmed in state-prediction-tk03-h16 as "EQUAL (C == D): C↓/D↑"
- **Clamping rule**: Negative levels are set to zero (explicitly mentioned in multiple skills)
- **Simultaneous adjustments**: All tank changes occur together (valve-comparison-adjustment)

## Execution Checklist
- **Input Validation**: 
  - Confirm valve is V3
  - Verify comparison is EQUAL (C=7, D=7)
- **Adjustment Application**:
  - C = max(7-1, 0) = 6
  - D = 7+1 = 8
  - A and B remain unchanged (1, 9)
- **Output**: [A, B, C, D] = [1, 9, 6, 8]

## Cautions
- Assumes EQUAL comparison follows C↓/D↑ pattern
- No impact on tanks A and B (only C/D affected)
- No overflow/clamping needed for this case

Current observations and environment feedback always override this skill.