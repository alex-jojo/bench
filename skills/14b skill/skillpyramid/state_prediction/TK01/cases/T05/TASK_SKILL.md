# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water level changes after opening a valve (V1, V2, or V3) by evaluating tank comparison states (HIGH, LOW, EQUAL) and applying valve-specific delta vectors.

## Possible Strategies
1. Identify the valve being opened (V1, V2, or V3)
2. Compare assigned tanks for the valve:
   - V1: A vs. B
   - V2: B vs. C
   - V3: C vs. D
3. Classify comparison as HIGH (left > right), LOW (left < right), or EQUAL
4. Retrieve delta vector from valve-specific rules (e.g., for V3 in LOW: [-1, 0, -1, +1])
5. Apply delta vector to all four tanks simultaneously: `new_level = max(0, current_level + delta[i])`

## Retrieved Lessons
- **valve-action-rule-application-based-on-tank-comparisons**: Provides procedural schema for delta application and tank comparison logic.
- **state-prediction-tk01-h14**: Confirms that for V3 in LOW (C < D), the delta vector is [-1, 0, -1, +1] (A decreases by 1, C decreases by 1, D increases by 1).
- **state-prediction-tk01-h06**: Notes that V3 in LOW affects C and D directly, but this is less relevant than h14's explicit rule for this case.

## Execution Checklist
1. **Identify Valve**: Confirm action is V3.
2. **Determine Comparison Case**:
   - For V3, compare C (3) and D (8) → LOW.
3. **Retrieve Delta Vector**:
   - From h14: V3 in LOW → [-1, 0, -1, +1].
4. **Apply Delta Vector**:
   - A: 6 + (-1) = 5
   - B: 4 + 0 = 4
   - C: 3 + (-1) = 2
   - D: 8 + 1 = 9
5. **Clamp Negative Values**: All results are non-negative.

## Cautions
- Delta vectors may vary between environments; rely on observed rules from relevant trajectories.
- Unobserved cases (e.g., V3 in HIGH or EQUAL) may require different rules.
- Always validate against environment-specific rule tables if available.

Current observations and environment feedback always override this skill.