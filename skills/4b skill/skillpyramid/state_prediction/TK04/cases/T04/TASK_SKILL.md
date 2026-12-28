# Valve Action Prediction for Tank System (TK04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specific valve (V1/V2/V3) based on the comparison case (HIGH/EQUAL/LOW) of the valve's assigned tanks.

## Possible Strategies
1. **Identify the Valve**: Confirm the specified valve (V1, V2, or V3) from the action input.
2. **Determine Comparison Case**: Compare the assigned tanks for the valve:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
   Use HIGH if left > right, EQUAL if equal, LOW if left < right.
3. **Retrieve Delta Vector**: Use the valve's rule table for the comparison case (e.g., `state-prediction-tk04-h06` for V2 LOW).
4. **Apply Delta to All Tanks**: Update all four tanks using the delta vector: `next_state[i] = max(0, before[i] + delta[i])`.
5. **Clamp Negative Values**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V2 (B/C)** with **LOW** (B < C) uses delta `[0, 0, 0, 1]` (from `state-prediction-tk04-h06` and `state-prediction-tk04-h11`).
- **Clamp values** to zero after applying deltas (from `valve-comparison-rule-inference-tk04`).

## Execution Checklist
1. **Confirm Valve**: The action is "V2".
2. **Compare Assigned Tanks**: B=5, C=8 → B < C → **LOW**.
3. **Apply Delta Vector**: Use `[0, 0, 0, 1]` for V2 LOW.
4. **Update Tanks**:
   - A: 9 + 0 = 9
   - B: 5 + 0 = 5
   - C: 8 + 0 = 8
   - D: 1 + 1 = 2
5. **Final State**: [9, 5, 8, 2].

## Cautions
- Ensure the delta vector matches both the valve and comparison case.
- Clamp values to zero if negative (though not needed here).
- Discrepancies in delta vectors across skills may exist but are resolved by the provided trajectory data.
- This skill assumes the delta vector applies to all tanks, even though valves only affect two.