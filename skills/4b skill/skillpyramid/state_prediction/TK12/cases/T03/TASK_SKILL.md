# Valve Rule Abstract Pattern for V3-LOW Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with a LOW comparison between tanks C and D.

## Possible Strategies
1. **Identify Valve**: Confirm the active valve is V3 (assigned to tanks C and D).
2. **Determine Comparison Case**: Compare C and D levels. If C < D, the case is LOW.
3. **Retrieve Delta Vector**: Use trajectory evidence to find the delta for V3 in LOW case.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping negative values to zero.

## Retrieved Lessons
- **Valve Rule Abstract Pattern**: Delta vectors are derived from comparison cases and applied to all tanks.
- **State Prediction H11**: V3's HIGH case uses delta [0, +1, -1, 0], implying LOW case may use [0, 0, +1, 0] (inferred from symmetry).
- **State Prediction H18**: V3-LOW case has no explicit evidence, but inferred from H11's HIGH case.

## Execution Checklist
- **Confirm Valve**: Action is V3.
- **Compare C and D**: C=3, D=4 → LOW.
- **Apply Delta**: Use [0, 0, +1, 0] (inferred from H11's HIGH case logic).
- **Update Tanks**:
  - A: max(0, 2 + 0) = 2
  - B: max(0, 1 + 0) = 1
  - C: max(0, 3 + 1) = 4
  - D: max(0, 4 + 0) = 4

## Cautions
- Delta vectors must match trajectory evidence, not assumptions about valve behavior.
- Inconsistent deltas in other trajectories (e.g., H12) suggest possible rule variations, but H11's logic is used here.
- Always clamp results to zero if negative.