# Valve V2 Equal Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 when the comparison between tanks B and C is EQUAL.

## Possible Strategies
1. **Identify Valve**: Confirm the active valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare B and C levels. If they are equal, the case is "EQUAL".
3. **Retrieve Delta Vector**: Use the delta vector for V2 in the EQUAL case, derived from trajectory evidence.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Rule Abstract Pattern**: Ensures consistent application of valve rules based on tank comparisons.
- **State Prediction TK12 H12**: Confirms that for V2 in EQUAL case, the delta vector is `[0, 0, +1, 0]`.
- **State Prediction TK12 H18**: Validates that V2's EQUAL case delta is consistent with observed trajectory data.

## Execution Checklist
- **Confirm Valve**: The action is explicitly "V2".
- **Compare B and C**: Check if B and C levels are equal (in this case, 1 and 1).
- **Apply Delta**: Use delta `[0, 0, +1, 0]` for V2 in EQUAL case.
- **Update Tanks**: 
  - A: max(0, 2 + 0) = 2
  - B: max(0, 1 + 0) = 1
  - C: max(0, 1 + 1) = 2
  - D: max(0, 1 + 0) = 1

## Cautions
- Requires predefined delta values for V2-EQUAL; if delta not found, fallback to default `[0,0,0,0]` changes.
- Trajectory evidence for V2-EQUAL is limited, so results depend on consistent rule application.
- Always verify delta vectors against available trajectory data to avoid contradictions.

Current observations and environment feedback always override this skill.