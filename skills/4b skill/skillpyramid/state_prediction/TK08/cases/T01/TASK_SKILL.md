# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to four tanks based on valve comparison cases. Each valve's effect depends on the relationship (HIGH, EQUAL, LOW) between its controlled tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left tank to the right tank (HIGH if left > right, EQUAL if equal, LOW if left < right).
3. Apply the fixed delta vector for the valve and comparison case to all four tanks.
4. Clamp tank levels to zero if negative.
5. Return updated levels [A, B, C, D].

## Retrieved Lessons
- **V3 (C/D) in LOW case**: Delta [0, 0, -1, +1] (from state-prediction-tk08-h13).
- **Valve rules**: All deltas are applied simultaneously to all four tanks, even if the valve only connects to two tanks.
- **Clamping**: Negative values are set to zero.

## Execution Checklist
- **Identify valve**: V3 (C/D).
- **Compare C and D**: C=6, D=7 → LOW.
- **Retrieve delta vector**: [0, 0, -1, +1].
- **Apply delta**:
  - A: 6 + 0 = 6
  - B: 7 + 0 = 7
  - C: 6 + (-1) = 5
  - D: 7 + 1 = 8
- **Clamp values**: All values are non-negative.

## Cautions
- Assumes delta vectors are fixed and correctly mapped to comparison cases.
- Overrides environment feedback if necessary.
- Only applies the specified valve's delta; others remain inactive.