# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specific valve (V1, V2, or V3) based on tank comparisons and pre-defined delta rules from observed trajectories.

## Possible Strategies
1. Identify the valve's connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the connected tanks to determine the state (HIGH/LOW/EQUAL)
3. Apply the trajectory-specific delta rules for the valve and comparison state
4. Clamp any negative levels to 0

## Retrieved Lessons
- **tank-comparison-based-valve-effect**: Core logic for comparing tank levels to determine the state (HIGH/LOW/EQUAL) for the active valve.
- **state-prediction-tk04-h10**: For V1 (A-B) with LOW comparison (A < B), increases B by +1.
- **state-prediction-tk04-h04**: Highlights the need to clamp negative levels to 0 after applying changes.
- **state-prediction-tk04-h01**: Shows that V1 HIGH changes A and B, but LOW behavior is less documented.

## Execution Checklist
1. Identify the valve action (V1 in this case)
2. Compare the connected tanks (A vs B for V1)
   - A = 2, B = 5 → Comparison state is LOW
3. Apply the rule from **state-prediction-tk04-h10** for V1 LOW:
   - Increase B by +1
4. Update the levels:
   - A remains 2
   - B becomes 5 + 1 = 6
   - C and D remain 7 and 5
5. Clamp any negative levels to 0 (not needed here)
6. Final levels: [2, 6, 7, 5]

## Cautions
- Delta rules are trajectory-specific and may not apply universally
- Untested scenarios (e.g., V1 LOW in other trajectories) require further validation
- Always clamp negative levels to 0 after applying changes
- Do not assume symmetry in delta rules (HIGH vs LOW may have different effects)

Current observations and environment feedback always override this skill.