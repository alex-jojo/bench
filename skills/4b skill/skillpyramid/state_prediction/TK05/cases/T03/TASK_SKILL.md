# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1, V2, or V3) based on the comparison between the valve's associated tanks. Apply fixed delta vectors derived from the comparison case and clamp negative values to zero.

## Possible Strategies
1. **Identify the valve** (V1: A/B, V2: B/C, V3: C/D) from the action input.
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's associated tanks using the current before state.
3. **Retrieve the delta vector** for the valve and comparison case from the rule table (e.g., "state-prediction-tk05-h02" for V2 EQUAL).
4. **Apply the delta vector** to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i]).
5. **Clamp negative values** to zero after applying the delta.

## Retrieved Lessons
- **Valve-driven-tank-level-prediction** (provides core logic for identifying valves, comparisons, and delta application).
- **state-prediction-tk05-h02** (confirms V2 EQUAL delta: [0, +1, 0, 0]).
- **state-prediction-tk05-h06** (confirms V2 EQUAL delta: [-1, 0, +1, -1] but this conflicts with the problem's constraints; prioritize direct rules for consistency).

## Execution Checklist
1. **Identify the valve**: Confirm action is "V2" (B/C).
2. **Determine comparison_case**: B=5, C=5 → EQUAL.
3. **Retrieve delta vector**: Use [0, +1, 0, 0] for V2 EQUAL (from "state-prediction-tk05-h02").
4. **Apply delta**:
   - A: 9 + 0 = 9
   - B: 5 + 1 = 6
   - C: 5 + 0 = 5
   - D: 7 + 0 = 7
5. **Clamp negative values**: All values are non-negative.

## Cautions
- **Delta consistency**: Prioritize direct rules (e.g., "state-prediction-tk05-h02") over conflicting trajectories.
- **Valve constraints**: Only the specified valve's tanks are affected, but delta vectors apply to all four tanks as per the problem's rules.
- **Unverified cases**: If no rule table is provided, use the five-step process described in the task instructions.