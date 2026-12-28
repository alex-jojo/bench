# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) based on the comparison between the valve's associated tanks.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) and its associated tanks.
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's two associated tanks.
3. **Retrieve the delta vector** for the valve and comparison case from established rules.
4. **Apply the delta vector** to all four tanks simultaneously, clamping values to non-negative integers.

## Retrieved Lessons
- **Valve-specific delta inference** (state-prediction-tk05-h18): For V1 (A/B) with HIGH (A > B), delta is `[-1, +1, 0, 0]`.
- **Comparison case analysis** (state-prediction-tk05-h02): HIGH comparisons between valve-assigned tanks determine delta vectors.
- **Delta vector application** (valve-driven-tank-level-prediction): Apply deltas to all four tanks simultaneously.

## Execution Checklist
1. **Identify the valve**: V1 (A/B).
2. **Compare A and B**: A=5, B=2 → A > B → HIGH.
3. **Retrieve delta vector**: For V1 HIGH → `[-1, +1, 0, 0]`.
4. **Apply delta**:
   - A: 5 + (-1) = 4
   - B: 2 + 1 = 3
   - C: 3 + 0 = 3
   - D: 6 + 0 = 6
5. **Clamp values**: All values are ≥ 0.

## Cautions
- **Assumes access to rules** for the specified valve and comparison case.
- **Comparison must match assigned tanks** for accurate delta application.
- **Unresolved cases** (e.g., missing delta vectors) require further trajectory data.

Current observations and environment feedback always override this skill.