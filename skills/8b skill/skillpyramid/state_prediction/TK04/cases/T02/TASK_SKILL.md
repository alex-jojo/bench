# Deterministic Valve Comparison Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to all four tanks simultaneously based on the comparison of a valve's connected tanks. This mechanism ensures deterministic state transitions through comparison-driven delta application.

## Possible Strategies
1. Confirm valve identity (V1) and its connected tanks (A & B)
2. Compare A and B to determine comparison case (EQUAL)
3. Retrieve delta vector for V1/EQUAL case using rules[action][comparison_case]
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **Valve V1 (A & B) EQUAL case**: Delta vector [-1, 0, +1, 0] (from state-prediction-tk04-h05)
- **Delta application**: All changes are applied simultaneously to all tanks
- **Clamping**: Ensure no tank level drops below zero

## Execution Checklist
- **Valve Identification**: Confirmed as V1 (A & B)
- **Comparison Case**: A=2, B=2 → EQUAL
- **Delta Vector**: [-1, 0, +1, 0] (from state-prediction-tk04-h05)
- **Simultaneous Updates**:
  - A: 2 + (-1) = 1
  - B: 2 + 0 = 2
  - C: 1 + 1 = 2
  - D: 2 + 0 = 2
- **Clamping**: All values are ≥0

## Cautions
- Assumes delta rules are available for specified valve/comparison
- Requires simultaneous updates to all tanks
- No evidence exists for EQUAL cases for V2/V3, but this task only involves V1
Current observations and environment feedback always override this skill.