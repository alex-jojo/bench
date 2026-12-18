# Valve Comparison Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on pre-defined delta rules for comparison cases.

## Possible Strategies
1. Confirm the specified valve (V2) and its connected tanks (B and C)
2. Evaluate comparison_case between B and C levels
3. Retrieve delta vector for V2's EQUAL case
4. Apply delta to all four tanks simultaneously

## Retrieved Lessons
- Use fixed delta vectors for valve operations as defined in state-prediction-tk04-h05
- Apply comparison-based delta rules from state-prediction-tk04-h16
- Clamp all resulting levels to zero using next_state[i] = max(0, before[i] + delta[i])

## Execution Checklist
1. Confirm valve is V2
2. Check B and C levels (9 and 9) → EQUAL
3. Apply delta vector for V2-EQUAL case ([0, +1, +1, 0] based on connected tanks)
4. Calculate new levels: 
   - A: max(0, 8 + 0) = 8
   - B: max(0, 9 + 1) = 10
   - C: max(0, 9 + 1) = 10
   - D: max(0, 8 + 0) = 8

## Cautions
- Assumes delta rules are defined for all comparison cases
- Clamps negative values to zero
- Requires correct delta vector for V2-EQUAL case
Current observations and environment feedback always override this skill.