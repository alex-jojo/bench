# Valve Delta Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve based on pre-defined delta rules derived from tank pair comparisons.

## Possible Strategies
1. **Identify the specified valve** (V1, V2, or V3) and its assigned tank pair.
2. **Compare the assigned tanks** to determine the comparison case (LOW, EQUAL, HIGH).
3. **Retrieve the delta vector** for the valve and comparison case from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously, clamping any negative values to zero.

## Retrieved Lessons
- **Valve-delta-rules-based-on-comparison-cases**: Framework for applying delta rules based on valve comparisons.
- **State-prediction-tk03-h01**: Defines delta vectors for V1 (HIGH: [1, 0, 0, 0]), V2 (EQUAL: [-1, 0, -1, 0], HIGH: [0, 0, 0, +1]), and V3 (EQUAL: [-1, 0, -1, 0], LOW: [-1, +1, +1, 0]).
- **State-prediction-tk03-h17**: Confirms V1 LOW (A < B) uses [0, +1, 0, -1], but V1 HIGH (A > B) uses [1, 0, 0, 0].

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve is V1 (A-B), V2 (B-C), or V3 (C-D).
2. **Determine Comparison Case**:
   - For V1: Compare A and B. If A > B → HIGH.
   - For V2: Compare B and C. If B > C → HIGH.
   - For V3: Compare C and D. If C > D → HIGH.
3. **Fetch Delta Vector**:
   - **V1 HIGH**: [1, 0, 0, 0]
   - **V2 HIGH**: [0, 0, 0, +1]
   - **V3 HIGH**: [0, 0, -1, 0]
4. **Apply Delta**:
   - Update all four tanks using `next_state[i] = max(0, before[i] + delta[i])`.

## Cautions
- Delta vectors apply to all four tanks simultaneously, even if the valve affects only two tanks.
- Use the rule table for exact delta values; untested cases may require further validation.
- Current observations and environment feedback always override this skill.