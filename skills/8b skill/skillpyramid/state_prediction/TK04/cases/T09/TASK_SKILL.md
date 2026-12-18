# Deterministic Valve Comparison Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to all four tanks simultaneously based on the comparison of a valve's connected tanks. This mechanism ensures deterministic state transitions through comparison-driven delta application.

## Possible Strategies
1. Identify the valve (V3 in this case)
2. Compare connected tanks (C and D for V3)
3. Retrieve delta vector for EQUAL comparison case
4. Apply delta to all tanks simultaneously

## Retrieved Lessons
- For V3 (C-D connection), EQUAL comparison case uses delta [0, 0, 0, +1] (from state-prediction-tk04-h05 and state-prediction-tk04-h19)
- All changes are applied simultaneously to all tanks
- Levels are clamped to zero if negative (not needed here)

## Execution Checklist
- Confirm valve is V3
- Verify C and D levels are equal (5=5)
- Apply delta [0, 0, 0, +1] to all tanks
- Ensure no negative levels (none in this case)

## Cautions
- Assumes delta rules for V3 EQUAL case are correctly applied
- No other valves are active
- Comparison case must be accurately determined

Current observations and environment feedback always override this skill.