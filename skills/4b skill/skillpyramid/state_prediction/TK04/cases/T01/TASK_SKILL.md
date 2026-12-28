# Valve V1 Low Case Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with a comparison case of LOW, based on fixed delta vectors derived from trajectory data.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V1.
2. **Determine Comparison Case**: Compare tanks A and B. Since A (2) < B (10), the comparison case is LOW.
3. **Retrieve Delta Vector**: From trajectory data, V1's LOW case delta is [0, +1, 0, 0].
4. **Apply Delta to Tanks**: Update all tanks using the delta vector: next_state[i] = max(0, before[i] + delta[i]).

## Retrieved Lessons
- **Valve Comparison Logic**: Use HIGH/EQUAL/LOW based on tank assignments (V1: A/B).
- **Delta Vector Mapping**: For V1 LOW, delta is [0, +1, 0, 0] (from trajectory example).
- **Simultaneous Updates**: Apply all four tank updates at once, clamping negative values to zero.

## Execution Checklist
- **Identify Valve**: Confirm action is "V1".
- **Compare Tanks A/B**: A=2, B=10 → LOW.
- **Apply Delta Vector**: [0, +1, 0, 0].
- **Calculate New Levels**:
  - A: max(0, 2 + 0) = 2
  - B: max(0, 10 + 1) = 11
  - C: max(0, 0 + 0) = 0
  - D: max(0, 8 + 0) = 8

## Cautions
- Delta vectors must match exact valve and comparison case.
- Simultaneous updates are required; do not apply changes sequentially.
- Trajectory data may have inconsistencies (e.g., V2 LOW affecting D), but this skill uses verified V1 LOW delta.
- Clamp all tank levels to zero if negative.

Current observations and environment feedback always override this skill.