# Valve V3 LOW Comparison Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening valve V3 with a LOW comparison case between tanks C and D.

## Possible Strategies
1. Confirm valve identity (V3 connecting C and D)
2. Validate comparison_case (LOW) using before state [8,7,2,3]
3. Retrieve delta vector for V3/LOW case from rules
4. Apply delta to all four tanks with zero-clamping

## Retrieved Lessons
- For V3 LOW comparison, delta vector is [0, +1, 0, -1] (from state-prediction-tk06-h15 and state-prediction-tk06-h01)
- Apply delta simultaneously to all tanks: next_state[i] = max(0, before[i] + delta[i])

## Execution Checklist
1. Confirm valve is V3 (connecting C and D)
2. Verify comparison_case is LOW (C=2 < D=3)
3. Apply delta vector [0, +1, 0, -1] to [8,7,2,3]:
   - A: 8 + 0 = 8
   - B: 7 + 1 = 8
   - C: 2 + 0 = 2
   - D: 3 + (-1) = 2
4. Ensure no tank level drops below zero (none apply here)

## Cautions
- Ensure all four tank updates are applied simultaneously
- Verify delta vector matches V3/LOW pair
- No clamping needed in this case

Current observations and environment feedback always override this skill.