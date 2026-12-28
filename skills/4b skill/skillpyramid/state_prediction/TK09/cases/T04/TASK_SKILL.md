# State Prediction for Valve V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with the given before state and comparison case.

## Possible Strategies
1. **Identify the specified valve** (V3 in this case).
2. **Determine the comparison case** from the before state: Compare tanks C and D (since V3 is assigned to C and D).
3. **Retrieve the delta vector** for V3 and the comparison case (HIGH, as C > D).
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values to zero** if necessary.

## Retrieved Lessons
- **Valve V3 (C & D)**: 
  - **Comparison: HIGH (C > D)** → Delta: `[0, 0, +1, 0]` (from state-prediction-tk09-h02 and state-prediction-tk09-h20).
  - This delta affects all four tanks, even though valves are assigned to only two tanks (as per retrieved skills).

## Execution Checklist
- **Identify valve**: V3 is specified.
- **Determine comparison case**: C = 7, D = 2 → C > D → HIGH.
- **Retrieve delta vector**: For V3 and HIGH, delta = `[0, 0, +1, 0]`.
- **Apply delta**: 
  - A: 8 + 0 = 8
  - B: 7 + 0 = 7
  - C: 7 + 1 = 8
  - D: 2 + 0 = 2
- **Clamp to zero**: All values are non-negative, so no changes needed.

## Cautions
- Assumes the rule table for V3 and HIGH comparison case is consistent (as per retrieved skills).
- Clamping to zero is always applied, even if not explicitly mentioned in the rules.
- Conflicting rules in other retrieved skills (e.g., V2's LOW case) do not affect this specific scenario.
- Current observations and environment feedback always override this skill.