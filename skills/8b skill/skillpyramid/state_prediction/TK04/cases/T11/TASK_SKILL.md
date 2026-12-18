# Valve Comparison Delta Application Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to all four tanks simultaneously based on the comparison of a valve's connected tanks. This mechanism ensures deterministic state transitions through comparison-driven delta application.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks.
2. Compare the left tank (A for V1, B for V2, C for V3) to the right tank (B for V1, C for V2, D for V3).
3. Retrieve the delta vector for the valve and comparison case using the rules:
   - **V3 (C & D) EQUAL**: `[0, 0, 0, +1]` (from state-prediction-tk04-h01 and state-prediction-tk04-h05)
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative levels to zero.

## Retrieved Lessons
- **Valve Delta Rules**: Use fixed delta vectors for each valve-comparison pair (state-prediction-tk04-h01, state-prediction-tk04-h05).
- **Simultaneous Updates**: Apply deltas to all tanks at once (state-prediction-tk04-h06).
- **Clamping**: Ensure levels are non-negative after updates (state-prediction-tk04-h16).

## Execution Checklist
- **Identify Valve**: Confirm action is V3.
- **Determine Comparison**: Check C (4) and D (4) are equal.
- **Retrieve Delta**: Use `[0, 0, 0, +1]` for V3 EQUAL.
- **Apply Deltas**:
  - A: 9 + 0 = 9
  - B: 5 + 0 = 5
  - C: 4 + 0 = 4
  - D: 4 + 1 = 5
- **Clamp Levels**: All values are non-negative.

## Cautions
- Ensure comparison is made between the correct tanks for the valve.
- Apply all deltas simultaneously to maintain consistency.
- Clamp results to zero if negative, as unclamped values are invalid.

Current observations and environment feedback always override this skill.