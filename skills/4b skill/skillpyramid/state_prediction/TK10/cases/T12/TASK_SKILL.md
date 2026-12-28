# Valve V3 Equal Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 when the comparison between tanks C and D is EQUAL, following fixed delta rules.

## Possible Strategies
1. Identify valve V3 and its assigned tanks (C and D).
2. Compare tanks C and D to determine the comparison_case (EQUAL).
3. Retrieve the delta vector for V3/EQUAL from the rules in state-prediction-tk10-h04: [1, 1, 0, -1].
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Delta Rules**: From state-prediction-tk10-h04, V3's EQUAL case delta is [1, 1, 0, -1].
- **Comparison Logic**: Compare tanks C and D before opening the valve.
- **Delta Application**: Apply changes to all four tanks simultaneously, even if only two are directly connected to the valve.

## Execution Checklist
- Confirm the active valve is V3.
- Check tanks C and D: C=2, D=2 → comparison_case is EQUAL.
- Apply delta vector [1, 1, 0, -1] to [9, 1, 2, 2]:
  - A: 9 + 1 = 10
  - B: 1 + 1 = 2
  - C: 2 + 0 = 2
  - D: 2 + (-1) = 1
- Clamp all values to zero if negative (no clamping needed here).

## Cautions
- Assumes consistency in delta rules from state-prediction-tk10-h04. If conflicting rules exist (e.g., from state-prediction-tk10-h02), prioritize the most specific or recently validated rule.
- The delta vector [1, 1, 0, -1] may vary if further trajectory data contradicts it.
- Current observations and environment feedback always override this skill.