# Valve Impact Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, based on the comparison case between its connected tanks and predefined delta rules.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) and its connected tanks.
2. **Determine the comparison case** (HIGH, EQUAL, LOW) between the connected tanks.
3. **Retrieve the delta vector** for the specified valve and comparison case from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Delta Rules**: 
  - For **V2 (B and C)**, the delta vector for **EQUAL** comparison is `[0, 0, +1, 0]` (from `state-prediction-tk01-h12`).
  - This rule is applied to all four tanks simultaneously, with clamping to zero for negative results.

## Execution Checklist
- **Valve Identification**: Confirm the specified valve is **V2**.
- **Comparison Case**: Verify **B and C** are equal (4 and 4 in the initial state).
- **Delta Vector**: Use `[0, 0, +1, 0]` for V2's EQUAL case.
- **Apply Delta**: 
  - A: `7 + 0 = 7`
  - B: `4 + 0 = 4`
  - C: `4 + 1 = 5`
  - D: `6 + 0 = 6`
- **Clamping**: All values are non-negative, so no clamping needed.

## Cautions
- **Rule Specificity**: Ensure the delta vector is explicitly tied to the valve and comparison case (e.g., V2's EQUAL case).
- **Simultaneous Updates**: All tank levels are updated at once, not sequentially.
- **Unresolved Cases**: If the comparison case is not explicitly covered by rules, further evidence may be required.

Current observations and environment feedback always override this skill.