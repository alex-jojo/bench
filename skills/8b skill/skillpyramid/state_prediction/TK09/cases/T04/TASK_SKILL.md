# Valve State Prediction (TK09)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in [A, B, C, D] order after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. **Identify the valve** (V3 in this case) and its connected tanks (C and D).
2. **Compare the connected tanks** to determine the comparison_case (HIGH, EQUAL, LOW).
3. **Retrieve the delta vector** for the valve-comparison pair from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **Valve V3 (C-D) HIGH case**: Delta vector `[0, 0, +1, 0]` (from `state-prediction-tk09-h14` and `state-prediction-tk09-h20`).
- **Clamping rule**: All tank levels must be ≥0 after applying deltas.
- **Fixed deltas**: The delta vector is fixed per valve-comparison pair and cannot be modified.

## Execution Checklist
- **Step 1: Identify Valve**  
  - Valve: V3 (connected to C and D).

- **Step 2: Determine Comparison Case**  
  - Before state: [8, 7, 7, 2].  
  - C = 7, D = 2 → C > D → **HIGH**.

- **Step 3: Retrieve Delta Vector**  
  - For V3 and HIGH: `[0, 0, +1, 0]`.

- **Step 4: Apply Delta Vector**  
  - A: 8 + 0 = 8  
  - B: 7 + 0 = 7  
  - C: 7 + 1 = 8  
  - D: 2 + 0 = 2  
  - Clamp all values to ≥0 (no negative values here).

## Cautions
- **Rule consistency**: Conflicting delta vectors for V3 HIGH were observed in retrieved skills, but `[0, 0, +1, 0]` is prioritized due to direct evidence in `state-prediction-tk09-h14`.
- **Clamping**: Ensure no tank level drops below 0.
- **No extrapolation**: Only use deltas defined for tested cases (V3 HIGH is explicitly supported).

Current observations and environment feedback always override this skill.