# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a single valve (V1, V2, or V3) based on the comparison between the valve's associated tanks. Apply fixed delta vectors derived from the comparison case.

## Possible Strategies
1. **Identify the valve** (V1: A/B, V2: B/C, V3: C/D) based on the action input.
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's two associated tanks using the `before` state.
3. **Retrieve the delta vector** for the valve and comparison case from the provided rules (e.g., `state-prediction-tk05-h02` for V3 HIGH).
4. **Apply the delta vector** to all four tanks simultaneously: `next_state[i] = max(0, before[i] + delta[i])`.
5. **Clamp negative values** to zero after applying the delta.

## Retrieved Lessons
- **Valve-driven logic**: V3 (C/D) with HIGH comparison uses delta `[0, 0, 0, -1]` (from `state-prediction-tk05-h02`).
- **Comparison rules**: HIGH means left tank > right tank (C > D in this case).
- **Delta application**: All four tanks are updated with the same vector, even if only two are directly associated with the valve.

## Execution Checklist
1. **Identify valve**: Confirm action is `V3` (C/D).
2. **Compare tanks**: Check `before` state: C=7, D=4 → C > D → HIGH.
3. **Retrieve delta**: Use `state-prediction-tk05-h02` for V3 HIGH → `[0, 0, 0, -1]`.
4. **Apply delta**:
   - A: 2 + 0 = 2
   - B: 4 + 0 = 4
   - C: 7 + 0 = 7
   - D: 4 + (-1) = 3
5. **Clamp negatives**: All values are non-negative → final state `[2, 4, 7, 3]`.

## Cautions
- **Delta consistency**: Ensure the retrieved delta vector matches the valve and comparison case (e.g., avoid unintended changes to non-associated tanks).
- **Comparison accuracy**: Double-check the comparison between the valve's two tanks (e.g., C > D for V3 HIGH).
- **Environment overrides**: Current observations and feedback always take precedence over predefined rules.

Current observations and environment feedback always override this skill.